"""Typed AST, static semantic validator, and mutation generator for .flaw programs."""

from __future__ import annotations

from dataclasses import dataclass, replace
from enum import StrEnum

FieldValue = bool | int | str | tuple[str, ...]


class ClauseKind(StrEnum):
    DEFINITION = "definition"
    RULE = "rule"
    CONDITION = "condition"
    PROHIBITION = "prohibition"
    OBLIGATION = "obligation"


@dataclass(frozen=True)
class SourceSpan:
    filename: str
    line: int
    column: int


@dataclass(frozen=True)
class ClauseDecl:
    kind: ClauseKind
    name: str
    section: str
    fields: dict[str, FieldValue]
    span: SourceSpan

    def get_bool(self, key: str) -> bool:
        val = self.fields[key]
        if not isinstance(val, bool):
            raise TypeError(f"{self.section}.{key}: expected bool, got {type(val).__name__}")
        return val

    def get_int(self, key: str) -> int:
        val = self.fields[key]
        if isinstance(val, bool) or not isinstance(val, int):
            raise TypeError(f"{self.section}.{key}: expected int, got {type(val).__name__}")
        return val

    def get_str(self, key: str) -> str:
        val = self.fields[key]
        if not isinstance(val, str):
            raise TypeError(f"{self.section}.{key}: expected str, got {type(val).__name__}")
        return val


@dataclass(frozen=True)
class Program:
    title: str
    edition: str
    clauses: tuple[ClauseDecl, ...]

    def clause(self, section: str) -> ClauseDecl:
        for item in self.clauses:
            if item.section == section:
                return item
        raise KeyError(f"Unknown section {section!r}")


@dataclass(frozen=True)
class FieldSpec:
    kind: str  # "bool", "int", "enum", "str"
    choices: tuple[str, ...] = ()
    min_val: int | None = None
    max_val: int | None = None
    semantic: bool = True
    alternate: FieldValue | None = None


@dataclass(frozen=True)
class ClauseSpec:
    kind: ClauseKind
    name: str
    section: str
    lean_theorem: str
    fields: dict[str, FieldSpec]


SCHEMA: tuple[ClauseSpec, ...] = (
    ClauseSpec(
        ClauseKind.DEFINITION,
        "control_threshold",
        "1.14",
        "Book.controlAgreement / RC3.controls",
        {
            "ownership_comparator": FieldSpec(
                "enum", ("greater_than", "at_least"), alternate="at_least"
            ),
            "ownership_percent": FieldSpec("int", min_val=1, max_val=100, alternate=51),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "grant_effective",
        "2.2",
        "Book.grantAgreement / RC3.grantEffective",
        {
            "effective_boundary": FieldSpec("enum", ("inclusive", "strict"), alternate="strict"),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.PROHIBITION,
        "patent_exclusions",
        "2.3",
        "Book.Normative.patentScopeAgreement / RC3.patentScope",
        {
            "excludes_removed_code": FieldSpec("bool", alternate=False),
            "excludes_external_combinations": FieldSpec("bool", alternate=False),
            "excludes_independent_infringement": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.CONDITION,
        "grant_track_conditions",
        "2.7",
        "Book.trackAgreement / RC3.grantConditions",
        {
            "reciprocity_condition_scope": FieldSpec(
                "enum", ("copyright_only", "copyright_and_patent"), alternate="copyright_and_patent"
            ),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "source_distribution",
        "3.1",
        "Book.Normative.sourceTermsAgreement / RC3.sourceTerms",
        {
            "forbids_source_restriction": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "executable_distribution",
        "3.2",
        "Book.deliveryAgreement & execRightsAgreement / RC3.executableTerms",
        {
            "source_reference": FieldSpec("enum", ("3.1", "3.4"), alternate="3.4"),
            "fee_ceiling_boundary": FieldSpec("enum", ("inclusive", "strict"), alternate="strict"),
            "preserves_source_rights": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.PROHIBITION,
        "notice_alteration",
        "3.4",
        "Book.Normative.noticeChangeAgreement / RC3.noticeChange",
        {
            "forbids_substantive_notice_edit": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "statutory_impossibility",
        "4",
        "Book.Normative.impossibilityAgreement / RC3.impossibility",
        {
            "excludes_private_nda": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "termination_and_cure",
        "5.1",
        "Book.cureAgreement & cureStatusAgreement / RC3.cureStatus",
        {
            "notice_days": FieldSpec("int", min_val=1, max_val=365, alternate=61),
            "cure_days": FieldSpec("int", min_val=1, max_val=365, alternate=31),
            "repeat_or_willful_requires_writing": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "patent_litigation_termination",
        "5.2",
        "Book.Normative.patentTerminationAgreement & contributorStatusAgreement",
        {
            "excludes_defensive_claims": FieldSpec("bool", alternate=False),
            "terminates_all_contributors": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "end_user_survival",
        "5.3",
        "Book.survivalAgreement / RC3.survives",
        {
            "survival_boundary": FieldSpec("enum", ("strict", "inclusive"), alternate="inclusive"),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "default_version",
        "10.2",
        "Book.versionAgreement / RC3.versionAllowed",
        {
            "omitted_version_default": FieldSpec(
                "enum", ("received_only", "later_canonical"), alternate="later_canonical"
            ),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.OBLIGATION,
        "secondary_incompat_notice",
        "10.4",
        "Book.Normative.incompatNoticeAgreement / RC3.incompatibilityNotice",
        {
            "must_attach_exhibit_b": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.DEFINITION,
        "monetization_triggers",
        "11.1",
        "Book.Normative.triggerAgreement / RC3.trigger",
        {
            "service_requires_material_enabling": FieldSpec("bool", alternate=False),
            "internal_tool_requires_material_enabling": FieldSpec("bool", alternate=False),
            "tied_funding_requires_material_enabling": FieldSpec("bool", alternate=False),
            "exemptions_excluded": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.CONDITION,
        "public_availability",
        "11.3(a)",
        "Book.initialAgreement & conditionNecessityAgreement / RC3.assess",
        {
            "condition_necessary": FieldSpec("bool", alternate=False),
            "deadline_boundary": FieldSpec("enum", ("inclusive", "strict"), alternate="strict"),
            "trigger_event_selection": FieldSpec(
                "enum", ("earliest", "latest"), alternate="latest"
            ),
            "routes_reference": FieldSpec("enum", ("11.3(c)", "11.3(g)"), alternate="11.3(g)"),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "official_routes",
        "11.3(c)",
        "Book.forkAgreement & qualifiesAgreement / RC3.qualifies",
        {
            "fork_requires_exact_base": FieldSpec("bool", alternate=False),
            "patch_requires_description": FieldSpec("bool", alternate=False),
            "fallback_only_when_unavailable": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "continuing_availability",
        "11.3(d,e)",
        "Book.availabilityAgreement & withdrawalAgreement / RC3.continuity",
        {
            "forbids_intentional_withdrawal": FieldSpec("bool", alternate=False),
            "outside_interference_cure_days": FieldSpec(
                "int", min_val=1, max_val=365, alternate=31
            ),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "separate_permission",
        "11.3(g)",
        "Book.permissionAgreement / RC3.underAuthority",
        {
            "required_holders": FieldSpec("enum", ("all", "any"), alternate="any"),
            "delegated_representative_allowed": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "secondary_election",
        "11.6",
        "Book.electionAgreement / RC3.displaced",
        {
            "election_displacement": FieldSpec(
                "enum", ("conflict_only", "unconditional"), alternate="unconditional"
            ),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
    ClauseSpec(
        ClauseKind.RULE,
        "ai_agent_notice",
        "11.7",
        "Book.dutyAgreement & adviseAgreement / RC3.noticeDuty & RC3.advise",
        {
            "inclusion_required": FieldSpec("bool", alternate=False),
            "agent_is_guidance_only": FieldSpec("bool", alternate=False),
            "agent_must_confirm_operator": FieldSpec("bool", alternate=False),
            "agent_avoids_publishing_secrets": FieldSpec("bool", alternate=False),
            "lean_predicate": FieldSpec("str", semantic=False),
        },
    ),
)

SCHEMA_BY_SECTION: dict[str, ClauseSpec] = {spec.section: spec for spec in SCHEMA}


def validate_program(program: Program) -> None:
    """Validate structure, types, ranges, and closed enums of a .flaw Program."""
    if not program.title.strip():
        raise ValueError("Program title must not be empty")
    if not program.edition.strip():
        raise ValueError("Program edition must not be empty")

    seen: set[str] = set()
    for decl in program.clauses:
        loc = f"{decl.span.filename}:{decl.span.line}:{decl.span.column}"
        if decl.section in seen:
            raise ValueError(f"{loc}: duplicate clause @{decl.section}")
        seen.add(decl.section)
        spec = SCHEMA_BY_SECTION.get(decl.section)
        if spec is None:
            raise ValueError(f"{loc}: unknown clause section @{decl.section}")
        if decl.kind != spec.kind:
            raise ValueError(
                f"{loc}: clause @{decl.section} must be {spec.kind.value!r}, "
                f"got {decl.kind.value!r}"
            )
        expected_keys = set(spec.fields)
        actual_keys = set(decl.fields)
        missing = sorted(expected_keys - actual_keys)
        extra = sorted(actual_keys - expected_keys)
        if missing or extra:
            raise ValueError(
                f"{loc}: clause @{decl.section} field mismatch "
                f"(missing={missing}, unexpected={extra})"
            )
        for key, fspec in spec.fields.items():
            val = decl.fields[key]
            if fspec.kind == "bool":
                if not isinstance(val, bool):
                    raise ValueError(f"{loc}: {decl.section}.{key} must be bool")
            elif fspec.kind == "int":
                if isinstance(val, bool) or not isinstance(val, int):
                    raise ValueError(f"{loc}: {decl.section}.{key} must be int")
                if fspec.min_val is not None and val < fspec.min_val:
                    raise ValueError(
                        f"{loc}: {decl.section}.{key}={val} below minimum {fspec.min_val}"
                    )
                if fspec.max_val is not None and val > fspec.max_val:
                    raise ValueError(
                        f"{loc}: {decl.section}.{key}={val} above maximum {fspec.max_val}"
                    )
            elif fspec.kind == "enum":
                if not isinstance(val, str) or val not in fspec.choices:
                    raise ValueError(
                        f"{loc}: {decl.section}.{key}={val!r} not in {fspec.choices}"
                    )
            elif fspec.kind == "str":
                if not isinstance(val, str) or not val.strip():
                    raise ValueError(f"{loc}: {decl.section}.{key} must be non-empty str")

    expected_sections = [spec.section for spec in SCHEMA]
    actual_sections = [c.section for c in program.clauses]
    if actual_sections != expected_sections:
        missing_secs = sorted(set(expected_sections) - set(actual_sections))
        raise ValueError(
            f"Clause order/completeness mismatch (missing={missing_secs}, "
            f"expected={expected_sections}, got={actual_sections})"
        )


def semantic_fields(program: Program) -> dict[str, dict[str, FieldValue]]:
    """Extract only the semantically operative fields per section."""
    out: dict[str, dict[str, FieldValue]] = {}
    for decl in program.clauses:
        spec = SCHEMA_BY_SECTION[decl.section]
        out[decl.section] = {
            key: decl.fields[key]
            for key, fspec in spec.fields.items()
            if fspec.semantic
        }
    return out


def mutate_field(program: Program, section: str, field: str, new_value: FieldValue) -> Program:
    """Return a copy of Program with a single clause field replaced."""
    updated: list[ClauseDecl] = []
    found = False
    for decl in program.clauses:
        if decl.section == section:
            if field not in decl.fields:
                raise KeyError(f"Unknown field {field!r} in section {section!r}")
            new_fields = dict(decl.fields)
            new_fields[field] = new_value
            updated.append(replace(decl, fields=new_fields))
            found = True
        else:
            updated.append(decl)
    if not found:
        raise KeyError(f"Unknown section {section!r}")
    return replace(program, clauses=tuple(updated))


def _contrasting_value(fspec: FieldSpec, current: FieldValue) -> FieldValue:
    """Pick a valid contrasting value for mutation testing regardless of baseline edition."""
    if fspec.alternate is not None and fspec.alternate != current:
        return fspec.alternate
    if fspec.kind == "bool":
        assert isinstance(current, bool)
        return not current
    if fspec.kind == "enum":
        for choice in fspec.choices:
            if choice != current:
                return choice
    if fspec.kind == "int":
        assert isinstance(current, int) and not isinstance(current, bool)
        hi = fspec.max_val if fspec.max_val is not None else current + 1
        lo = fspec.min_val if fspec.min_val is not None else current - 1
        if current + 1 <= hi:
            return current + 1
        if current - 1 >= lo:
            return current - 1
    raise ValueError(f"No valid contrasting value for {fspec} given {current!r}")


def all_mutations(program: Program) -> list[tuple[str, Program]]:
    """Generate one single-field semantic mutation for every operative field (41 total)."""
    mutants: list[tuple[str, Program]] = []
    for spec in SCHEMA:
        decl = program.clause(spec.section)
        for key, fspec in spec.fields.items():
            if not fspec.semantic:
                continue
            alt = _contrasting_value(fspec, decl.fields[key])
            mutants.append((f"{spec.section}.{key}", mutate_field(program, spec.section, key, alt)))
    return mutants
