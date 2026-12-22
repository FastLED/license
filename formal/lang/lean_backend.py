"""Lean 4 codegen backend, canonical slot compiler, and proof/mutation verifier for .flaw."""

from __future__ import annotations

import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

from formal.book.compiler import PIN, assemble, digest, load
from formal.lang.ast import Program, all_mutations, semantic_fields, validate_program
from formal.lang.legalese import compile_document_legalese, decompile_document_legalese

ROOT = Path(__file__).resolve().parent.parent.parent
LEAN_MODULES = (
    "Domain",
    "Reciprocity",
    "History",
    "Grants",
    "Distribution",
    "Remedies",
    "Notice",
    "book/Policy",
    "book/Normative",
    "book/Rules",
)


@dataclass(frozen=True)
class LeanVerificationReport:
    lean_theorem_verified: bool
    slots_matched_rc3: bool
    mutations_checked: int
    mutations_rejected: int
    rc3_sha256_matched: bool


def _b(v: bool) -> str:
    return "true" if v else "false"


def _boundary(raw: str) -> str:
    return ".inclusive" if raw == "inclusive" else ".strict"


def to_slots(program: Program) -> dict[str, str]:
    """Compile a validated .flaw Program into the 41 canonical Lean/book rule slots."""
    validate_program(program)
    c = program.clause
    return {
        "control": (
            "greater"
            if c("1.14").get_str("ownership_comparator") == "greater_than"
            else "inclusive"
        ),
        "ownership": str(c("1.14").get_int("ownership_percent")),
        "grant": c("2.2").get_str("effective_boundary"),
        "patent_removed": "removed" if c("2.3").get_bool("excludes_removed_code") else "retained",
        "patent_combo": (
            "except" if c("2.3").get_bool("excludes_external_combinations") else "even"
        ),
        "patent_absent": (
            "absent" if c("2.3").get_bool("excludes_independent_infringement") else "present"
        ),
        "track": (
            "copyright"
            if c("2.7").get_str("reciprocity_condition_scope") == "copyright_only"
            else "both"
        ),
        "source_restrict": (
            "may_not" if c("3.1").get_bool("forbids_source_restriction") else "may"
        ),
        "source": c("3.2").get_str("source_reference"),
        "charge": c("3.2").get_str("fee_ceiling_boundary"),
        "exec_rights": "prohibit" if c("3.2").get_bool("preserves_source_rights") else "may",
        "notice_alter": (
            "may_not" if c("3.4").get_bool("forbids_substantive_notice_edit") else "may"
        ),
        "impossibility_nda": "is_not" if c("4").get_bool("excludes_private_nda") else "is",
        "notice": str(c("5.1").get_int("notice_days")),
        "cure": str(c("5.1").get_int("cure_days")),
        "repeat_writing": (
            "unless" if c("5.1").get_bool("repeat_or_willful_requires_writing") else "even_if"
        ),
        "patent_defenses": (
            "excluding" if c("5.2").get_bool("excludes_defensive_claims") else "including"
        ),
        "patent_scope_term": (
            "all" if c("5.2").get_bool("terminates_all_contributors") else "sued_only"
        ),
        "survival": c("5.3").get_str("survival_boundary"),
        "omitted": (
            "received"
            if c("10.2").get_str("omitted_version_default") == "received_only"
            else "later"
        ),
        "incompat_attach": "must" if c("10.4").get_bool("must_attach_exhibit_b") else "may",
        "service_material": (
            "material" if c("11.1").get_bool("service_requires_material_enabling") else "touches"
        ),
        "internal_material": (
            "material"
            if c("11.1").get_bool("internal_tool_requires_material_enabling")
            else "touches"
        ),
        "funding_material": (
            "material"
            if c("11.1").get_bool("tied_funding_requires_material_enabling")
            else "touches"
        ),
        "exclusions_polarity": "are_not" if c("11.1").get_bool("exemptions_excluded") else "are",
        "cond_polarity": "only_if" if c("11.3(a)").get_bool("condition_necessary") else "if",
        "boundary": c("11.3(a)").get_str("deadline_boundary"),
        "choice": c("11.3(a)").get_str("trigger_event_selection"),
        "route": c("11.3(a)").get_str("routes_reference"),
        "fork": "exact" if c("11.3(c)").get_bool("fork_requires_exact_base") else "optional",
        "patch_desc": (
            "required" if c("11.3(c)").get_bool("patch_requires_description") else "optional"
        ),
        "fallback_guard": (
            "forbids" if c("11.3(c)").get_bool("fallback_only_when_unavailable") else "permits"
        ),
        "withdraw_prohibit": (
            "must_not" if c("11.3(d,e)").get_bool("forbids_intentional_withdrawal") else "may"
        ),
        "interference": str(c("11.3(d,e)").get_int("outside_interference_cure_days")),
        "holders": c("11.3(g)").get_str("required_holders"),
        "delegated": (
            "yes" if c("11.3(g)").get_bool("delegated_representative_allowed") else "no"
        ),
        "election": (
            "conflict"
            if c("11.6").get_str("election_displacement") == "conflict_only"
            else "unconditional"
        ),
        "inclusion": "required" if c("11.7").get_bool("inclusion_required") else "optional",
        "agent": "guidance" if c("11.7").get_bool("agent_is_guidance_only") else "binding",
        "agent_confirm": (
            "must" if c("11.7").get_bool("agent_must_confirm_operator") else "optional"
        ),
        "agent_secrets": (
            "avoid" if c("11.7").get_bool("agent_avoids_publishing_secrets") else "publish"
        ),
    }


def emit_lean_module(program: Program) -> str:
    """Compile a validated .flaw AST into a standalone, type-checked Lean 4 module."""
    validate_program(program)
    c = program.clause
    ctrl = (
        ".greater"
        if c("1.14").get_str("ownership_comparator") == "greater_than"
        else ".inclusive"
    )
    own = c("1.14").get_int("ownership_percent")
    grant_b = _boundary(c("2.2").get_str("effective_boundary"))
    track = (
        ".copyright"
        if c("2.7").get_str("reciprocity_condition_scope") == "copyright_only"
        else ".both"
    )
    charge_b = _boundary(c("3.2").get_str("fee_ceiling_boundary"))
    notice_d = c("5.1").get_int("notice_days")
    cure_d = c("5.1").get_int("cure_days")
    surv_b = _boundary(c("5.3").get_str("survival_boundary"))
    omitted = (
        ".received"
        if c("10.2").get_str("omitted_version_default") == "received_only"
        else ".later"
    )
    interf_d = c("11.3(d,e)").get_int("outside_interference_cure_days")
    fork = ".exact" if c("11.3(c)").get_bool("fork_requires_exact_base") else ".optional"
    holders = ".all" if c("11.3(g)").get_str("required_holders") == "all" else ".any"
    choice = (
        ".earliest" if c("11.3(a)").get_str("trigger_event_selection") == "earliest" else ".latest"
    )
    dead_b = _boundary(c("11.3(a)").get_str("deadline_boundary"))
    deleg = _b(c("11.3(g)").get_bool("delegated_representative_allowed"))
    elec = (
        ".conflict"
        if c("11.6").get_str("election_displacement") == "conflict_only"
        else ".unconditional"
    )
    inc = ".required" if c("11.7").get_bool("inclusion_required") else ".optional"
    agent = ".guidance" if c("11.7").get_bool("agent_is_guidance_only") else ".binding"

    lines = [
        "-- Auto-generated from .flaw legal logic AST. Do not edit by hand.",
        "import Rules",
        "import Normative",
        "",
        "namespace Book.Compiled",
        "open Book Book.Normative Book.Policy RC3",
        "",
        "def compiledNormative : Normative.Ir := {",
        "  patent := ⟨"
        f"{_b(c('2.3').get_bool('excludes_removed_code'))}, "
        f"{_b(c('2.3').get_bool('excludes_external_combinations'))}, "
        f"{_b(c('2.3').get_bool('excludes_independent_infringement'))}⟩",
        "  delivery := ⟨"
        f"{_b(c('3.1').get_bool('forbids_source_restriction'))}, "
        f"{_b(c('3.2').get_bool('preserves_source_rights'))}, "
        f"{_b(c('3.4').get_bool('forbids_substantive_notice_edit'))}, "
        f"{_b(c('4').get_bool('excludes_private_nda'))}⟩",
        "  termination := ⟨"
        f"{_b(c('5.1').get_bool('repeat_or_willful_requires_writing'))}, "
        f"{_b(c('5.2').get_bool('excludes_defensive_claims'))}, "
        f"{_b(c('5.2').get_bool('terminates_all_contributors'))}⟩",
        "  triggers := ⟨"
        f"{_b(c('11.1').get_bool('service_requires_material_enabling'))}, "
        f"{_b(c('11.1').get_bool('internal_tool_requires_material_enabling'))}, "
        f"{_b(c('11.1').get_bool('tied_funding_requires_material_enabling'))}, "
        f"{_b(c('11.1').get_bool('exemptions_excluded'))}⟩",
        "  reciprocity := ⟨"
        f"{_b(c('11.3(a)').get_bool('condition_necessary'))}, "
        f"{_b(c('11.3(c)').get_bool('patch_requires_description'))}, "
        f"{_b(c('11.3(c)').get_bool('fallback_only_when_unavailable'))}, "
        f"{_b(c('11.3(d,e)').get_bool('forbids_intentional_withdrawal'))}⟩",
        f"  incompatRequired := {_b(c('10.4').get_bool('must_attach_exhibit_b'))}",
        "  agent := ⟨"
        f"{_b(c('11.7').get_bool('agent_must_confirm_operator'))}, "
        f"{_b(c('11.7').get_bool('agent_avoids_publishing_secrets'))}⟩",
        "}",
        "",
        "def compiledRules : Book.Rules := {",
        f"  control := {ctrl}, ownership := {own}, grant := {grant_b}",
        f"  track := {track}",
        f"  source := .distribution, charge := {charge_b}, notice := {notice_d}, cure := {cure_d}",
        f"  survival := {surv_b}",
        f"  omitted := {omitted}, route := .upstream, interference := {interf_d}",
        f"  fork := {fork}",
        f"  holders := {holders}, permission := ⟨⟨{choice}, {dead_b}⟩, {deleg}⟩",
        f"  election := {elec}",
        f"  inclusion := {inc}, agent := {agent}",
        "  normative := compiledNormative",
        "}",
        "",
        "theorem compiledHasAll41Slots : (encode compiledRules).length = 41 := by rfl",
    ]
    if program.edition == "rc3":
        lines.extend(
            [
                "",
                "theorem compiledMatchesRC3 : compiledRules = Book.rc3 := by rfl",
                "theorem compiledEncodesRC3 : encode compiledRules = encode Book.rc3 := by rfl",
                "#print axioms compiledMatchesRC3",
                "#print axioms compiledEncodesRC3",
            ]
        )
    elif program.edition == "rc4-draft":
        lines.extend(
            [
                "",
                "theorem compiledMatchesRC4 : compiledRules = Book.rc4 := by rfl",
                "theorem compiledEncodesRC4 : encode compiledRules = encode Book.rc4 := by rfl",
                "#print axioms compiledMatchesRC4",
                "#print axioms compiledEncodesRC4",
            ]
        )
    lines.extend(["#print axioms compiledHasAll41Slots", "", "end Book.Compiled", ""])
    return "\n".join(lines)


def _transport(slots: dict[str, str]) -> str:
    return json.dumps(
        [{"id": k, "value": v} for k, v in slots.items()],
        sort_keys=True,
        separators=(",", ":"),
    )


def verify_with_lean(
    program: Program,
    *,
    check_mutations: bool = True,
    lean_bin: str | None = None,
) -> LeanVerificationReport:
    """Typecheck the generated Lean module, prove RC3 agreement, and run 41 AST mutations."""
    validate_program(program)
    exe = lean_bin or os.environ.get("LEAN", "lean")

    with TemporaryDirectory() as scratch:
        scratch_path = Path(scratch)
        env = {**os.environ, "LEAN_PATH": scratch}

        def lean(*args: str, payload: str = "") -> str:
            res = subprocess.run(
                [exe, "-DwarningAsError=true", *args],
                cwd=ROOT,
                env=env,
                input=payload,
                text=True,
                encoding="utf8",
                capture_output=True,
                timeout=120,
            )
            if res.returncode != 0:
                raise RuntimeError(f"Lean failed on {args}: {res.stdout}{res.stderr}")
            return res.stdout.strip()

        version = lean("--version")
        if "version 4.29.1," not in version:
            raise RuntimeError(f"Expected Lean 4.29.1, got: {version}")

        for mod in LEAN_MODULES:
            stem = mod.split("/")[-1]
            lean("-o", str(scratch_path / f"{stem}.olean"), f"formal/{mod}.lean")

        compiled_lean = scratch_path / "Compiled.lean"
        compiled_lean.write_text(emit_lean_module(program), encoding="utf8")
        axiom_out = lean(str(compiled_lean))
        if "does not depend on any axioms" not in axiom_out:
            raise RuntimeError(f"Unexpected axiom output from Compiled.lean:\n{axiom_out}")

        # Check exported slots match .flaw compiled slots, and verify Lean decode accepts them.
        exported_raw: list[dict[str, str]] = json.loads(
            lean("--run", "formal/book/Export.lean", "export")
        )
        exported_slots = {row["id"]: row["value"] for row in exported_raw}
        compiled_slots = to_slots(program)
        lean("--run", "formal/book/Export.lean", "check-valid", payload=_transport(compiled_slots))
        slots_matched_rc3 = compiled_slots == exported_slots

        # Verify compiled slots assemble into byte-identical RC3 LICENSE when edition == rc3.
        rc3_sha_ok = False
        if program.edition == "rc3":
            assembled = assemble(load(), compiled_slots, rc3_layout=True)
            rc3_sha_ok = digest(assembled) == PIN
            if not rc3_sha_ok:
                raise RuntimeError(
                    f"Assembled RC3 digest mismatch: expected {PIN}, got {digest(assembled)}"
                )

        # Verify standalone compiled legalese round-trips back to exact AST.
        base_legalese = compile_document_legalese(program)
        recovered_ast = decompile_document_legalese(base_legalese)
        if recovered_ast != semantic_fields(program):
            raise RuntimeError("Compiled legalese round-trip AST mismatch")

        mutations_checked = 0
        mutations_rejected = 0
        if check_mutations and program.edition in ("rc3", "rc4-draft"):
            batch_cmd = "check-batch" if program.edition == "rc3" else "check-batch-rc4"
            mutants = all_mutations(program)
            batch_payloads: list[str] = []
            for label, mutant in mutants:
                mut_legalese = compile_document_legalese(mutant)
                if mut_legalese == base_legalese:
                    raise RuntimeError(f"Silent mutation: {label} did not alter compiled legalese")
                if decompile_document_legalese(mut_legalese) != semantic_fields(mutant):
                    raise RuntimeError(f"Decompiler failed to recover mutation {label}")
                batch_payloads.append(_transport(to_slots(mutant)))

            verdicts = lean(
                "--run",
                "formal/book/Export.lean",
                batch_cmd,
                payload="\n".join(batch_payloads) + "\n",
            ).splitlines()
            if len(verdicts) != len(mutants):
                raise RuntimeError(
                    f"Batch verdict count mismatch: {len(verdicts)} vs {len(mutants)}"
                )
            for (label, _), verdict in zip(mutants, verdicts, strict=True):
                mutations_checked += 1
                if verdict.startswith("err:"):
                    mutations_rejected += 1
                else:
                    raise RuntimeError(f"Lean failed to reject mutated AST {label}: {verdict}")

    return LeanVerificationReport(
        lean_theorem_verified=True,
        slots_matched_rc3=slots_matched_rc3,
        mutations_checked=mutations_checked,
        mutations_rejected=mutations_rejected,
        rc3_sha256_matched=rc3_sha_ok,
    )
