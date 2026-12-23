#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Deterministic governance, metadata, link, and retrieval validator for docs/research/."""

from __future__ import annotations

import argparse
import re
import sys
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date
from pathlib import Path

YamlValue = str | bool | list["YamlValue"] | dict[str, "YamlValue"]
Frontmatter = dict[str, YamlValue]

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RESEARCH_DIR = ROOT / "docs/research"

ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MATTER_ID_RE = re.compile(r"^PR-\d{4}$")
AUTHORITY_ID_RE = re.compile(r"^AUTH-\d{4}$")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

RESEARCH_STATUSES = frozenset(
    {"unresearched", "in-progress", "partial", "answered", "superseded"}
)
LEGAL_REVIEW_STATUSES = frozenset(
    {"not-requested", "pending", "approved", "changes-required"}
)

CONTROLLED_DOCTRINES = frozenset(
    {
        "formation",
        "condition-covenant",
        "copyright-nexus",
        "preemption",
        "ownership",
        "standing",
        "scope",
        "termination",
        "registration",
        "limitations",
        "defenses",
        "evidence",
        "procedure",
        "conflicts",
        "remedies",
        "license-classification",
        "secondary-liability",
    }
)

CONTROLLED_REMEDIES = frozenset(
    {
        "prohibitory-injunction",
        "mandatory-injunction",
        "specific-performance",
        "source-disclosure",
        "discovery-production",
        "impoundment",
        "destruction",
        "actual-damages",
        "profits",
        "statutory-damages",
        "fees",
        "declaratory-relief",
        "contempt",
        "settlement-only",
        "post-judgment-enforcement",
        "none-threshold",
    }
)

AUTHORITY_TYPES = frozenset(
    {
        "case",
        "statute",
        "regulation",
        "license",
        "license-condition",
        "license-draft",
        "settlement",
        "administrative-material",
        "official-guidance",
        "secondary-source",
    }
)

CASE_POSTURES = frozenset(
    {
        "complaint",
        "temporary-restraining-order",
        "preliminary-injunction",
        "motion-to-dismiss",
        "judgment-on-pleadings",
        "summary-judgment",
        "trial-judgment",
        "default-judgment",
        "appellate-merits",
        "appellate-procedural",
        "settled",
        "dismissed-without-merits",
        "not-applicable",
    }
)

HIGH_RISK_POSTURES = frozenset(
    {
        "complaint",
        "temporary-restraining-order",
        "preliminary-injunction",
        "default-judgment",
        "settled",
    }
)

CASE_PRECEDENTIAL_WEIGHTS = frozenset(
    {
        "binding",
        "persuasive-published",
        "persuasive-trial",
        "nonprecedential",
        "default-only",
        "none-settlement",
        "none-allegation",
        "not-applicable",
    }
)

FORBIDDEN_NON_CASE_WEIGHTS = frozenset(
    {
        "binding",
        "persuasive-published",
        "persuasive-trial",
        "nonprecedential",
        "default-only",
        "none-allegation",
    }
)

CONTROLLED_LEGAL_EFFECTS = frozenset(
    {
        "operative-statute",
        "court-rule",
        "official-guidance",
        "technical-standard",
        "license-text",
        "settlement-record",
        "judicial-authority",
        "secondary-commentary",
    }
)

PROPOSITION_TREATMENTS = frozenset(
    {
        "holding",
        "dicta",
        "party-allegation",
        "requested-relief",
        "awarded-relief",
        "settlement-term",
        "official-license-text",
        "inference",
        "unresolved",
    }
)

FRESHNESS_CADENCE_DAYS: dict[str, int | None] = {
    "pending-docket": 90,
    "statute-or-rule": 365,
    "official-license": 365,
    "official-guidance": 365,
    "foreign-or-translated": 365,
    "final-judgment": 730,
    "settlement-or-secondary": 730,
    "recheck-required": None,
}

WEIGHT_RANK: dict[str, int] = {
    "binding": 0,
    "persuasive-published": 1,
    "persuasive-trial": 2,
    "nonprecedential": 3,
    "default-only": 4,
    "none-settlement": 5,
    "none-allegation": 6,
    "not-applicable": 7,
}


@dataclass(frozen=True)
class ResearchRecord:
    id: str
    path: Path
    frontmatter: Frontmatter
    body: str


@dataclass(frozen=True)
class FreshnessStatus:
    freshness_class: str
    review_due: str
    pending_docket: bool
    is_overdue: bool
    qualified_answer_required: bool
    current_source_check_required: bool
    reason: str


@dataclass(frozen=True)
class RouteMatchResult:
    exact_match: bool
    mismatches: tuple[str, ...]


@dataclass(frozen=True)
class PropositionHit:
    authority_id: str
    proposition_id: str
    treatment: str
    text: str
    pinpoint: str
    jurisdiction: str
    limit: str


def _parse_scalar(raw: str) -> YamlValue:
    val = raw.strip()
    if val == "[]":
        return []
    if val == "{}":
        return {}
    if val == "true":
        return True
    if val == "false":
        return False
    if (val.startswith('"') and val.endswith('"')) or (
        val.startswith("'") and val.endswith("'")
    ):
        inner = val[1:-1]
        if val.startswith('"'):
            return inner.replace('\\"', '"').replace("\\\\", "\\")
        return inner.replace("''", "'")
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        items: list[YamlValue] = []
        buf: list[str] = []
        quote: str | None = None
        for ch in inner:
            if quote is not None:
                buf.append(ch)
                if ch == quote:
                    quote = None
            elif ch in ('"', "'"):
                quote = ch
                buf.append(ch)
            elif ch == ",":
                items.append(_parse_scalar("".join(buf)))
                buf = []
            else:
                buf.append(ch)
        if buf:
            items.append(_parse_scalar("".join(buf)))
        return items
    return val


def parse_frontmatter(text: str, path: Path) -> tuple[Frontmatter, str]:
    """Parse YAML frontmatter subset (scalars, lists, 1-level dicts, list of dicts)."""
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter start delimiter")
    end = text.find("\n---\n", 4)
    if end == -1:
        if text.endswith("\n---"):
            end = len(text) - 4
            body = ""
        else:
            raise ValueError(f"{path}: missing YAML frontmatter end delimiter")
    else:
        body = text[end + 5 :]

    raw_lines = text[4:end].splitlines()
    data: Frontmatter = {}
    i = 0
    while i < len(raw_lines):
        line = raw_lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if line.startswith(" "):
            raise ValueError(f"{path}: unexpected top-level indentation: {line!r}")
        key, sep, rest = line.partition(":")
        if not sep:
            raise ValueError(f"{path}: malformed frontmatter line: {line!r}")
        key = key.strip()
        rest_s = rest.strip()
        if rest_s:
            data[key] = _parse_scalar(rest_s)
            i += 1
            continue

        # Collect indented block under `key:`
        i += 1
        block_lines: list[str] = []
        while i < len(raw_lines) and (raw_lines[i].startswith(" ") or not raw_lines[i].strip()):
            if raw_lines[i].strip():
                block_lines.append(raw_lines[i])
            i += 1

        if not block_lines:
            data[key] = []
            continue

        first_stripped = block_lines[0].lstrip()
        if first_stripped.startswith("- "):
            # Either list of scalars or list of dicts
            list_items: list[YamlValue] = []
            idx = 0
            while idx < len(block_lines):
                item_line = block_lines[idx]
                item_indent = len(item_line) - len(item_line.lstrip())
                stripped = item_line.lstrip()
                if not stripped.startswith("- "):
                    raise ValueError(f"{path}: malformed list item under {key}: {item_line!r}")
                after_dash = stripped[2:].strip()
                k2, sep2, v2 = after_dash.partition(":")
                has_nested = idx + 1 < len(block_lines) and (
                    len(block_lines[idx + 1]) - len(block_lines[idx + 1].lstrip()) > item_indent
                )
                if (
                    sep2
                    and (has_nested or not after_dash.startswith(("http://", "https://")))
                    and re.match(r"^[A-Za-z_][A-Za-z0-9_-]*$", k2.strip())
                ):
                        entry: dict[str, YamlValue] = {k2.strip(): _parse_scalar(v2)}
                        idx += 1
                        while idx < len(block_lines):
                            sub = block_lines[idx]
                            sub_indent = len(sub) - len(sub.lstrip())
                            if sub_indent <= item_indent:
                                break
                            sk, ssep, sv = sub.strip().partition(":")
                            if not ssep:
                                raise ValueError(
                                    f"{path}: malformed nested dict line under {key}: {sub!r}"
                                )
                            entry[sk.strip()] = _parse_scalar(sv)
                            idx += 1
                        list_items.append(entry)
                        continue
                list_items.append(_parse_scalar(after_dash))
                idx += 1
            data[key] = list_items
        else:
            mapping: dict[str, YamlValue] = {}
            for bl in block_lines:
                mk, msep, mv = bl.strip().partition(":")
                if not msep:
                    raise ValueError(f"{path}: malformed mapping line under {key}: {bl!r}")
                mapping[mk.strip()] = _parse_scalar(mv)
            data[key] = mapping

    return data, body


def load_matters(research_dir: Path = DEFAULT_RESEARCH_DIR) -> dict[str, ResearchRecord]:
    records: dict[str, ResearchRecord] = {}
    for path in sorted((research_dir / "matters").rglob("*.md")):
        fm, body = parse_frontmatter(path.read_text(encoding="utf8"), path)
        mid = str(fm.get("id", "")).strip()
        records[mid] = ResearchRecord(id=mid, path=path, frontmatter=fm, body=body)
    return records


def load_authorities(research_dir: Path = DEFAULT_RESEARCH_DIR) -> dict[str, ResearchRecord]:
    records: dict[str, ResearchRecord] = {}
    for path in sorted((research_dir / "authorities").rglob("*.md")):
        if path.name == "INDEX.md":
            continue
        fm, body = parse_frontmatter(path.read_text(encoding="utf8"), path)
        aid = str(fm.get("id", "")).strip()
        records[aid] = ResearchRecord(id=aid, path=path, frontmatter=fm, body=body)
    return records


def _parse_iso_date(raw: YamlValue | None) -> date | None:
    if not isinstance(raw, str) or not ISO_DATE_RE.match(raw):
        return None
    try:
        return date.fromisoformat(raw)
    except ValueError:
        return None


def assess_freshness(
    frontmatter: Mapping[str, YamlValue], *, as_of: date
) -> FreshnessStatus:
    """Evaluate operational stale-source status and abstention/recheck requirement (#22)."""
    fclass = str(frontmatter.get("freshness_class", "")).strip()
    review_due_raw = str(frontmatter.get("review_due", "")).strip()
    pending_docket = bool(frontmatter.get("pending_docket", False))

    if fclass == "recheck-required" or review_due_raw == "recheck-required" or not fclass:
        return FreshnessStatus(
            freshness_class=fclass or "recheck-required",
            review_due=review_due_raw or "recheck-required",
            pending_docket=pending_docket,
            is_overdue=True,
            qualified_answer_required=True,
            current_source_check_required=True,
            reason="Record freshness is unknown or explicitly marked recheck-required.",
        )

    due_date = _parse_iso_date(review_due_raw)
    if due_date is None:
        return FreshnessStatus(
            freshness_class=fclass,
            review_due=review_due_raw,
            pending_docket=pending_docket,
            is_overdue=True,
            qualified_answer_required=True,
            current_source_check_required=True,
            reason="Record review_due date is missing or invalid.",
        )

    is_overdue = as_of > due_date
    if pending_docket:
        return FreshnessStatus(
            freshness_class=fclass,
            review_due=review_due_raw,
            pending_docket=True,
            is_overdue=is_overdue,
            qualified_answer_required=True,
            current_source_check_required=True,
            reason="Pending docket requires live docket verification and qualified answer.",
        )
    if is_overdue:
        return FreshnessStatus(
            freshness_class=fclass,
            review_due=review_due_raw,
            pending_docket=False,
            is_overdue=True,
            qualified_answer_required=True,
            current_source_check_required=True,
            reason=f"Record review_due ({review_due_raw}) passed as of {as_of.isoformat()}.",
        )
    return FreshnessStatus(
        freshness_class=fclass,
        review_due=review_due_raw,
        pending_docket=False,
        is_overdue=False,
        qualified_answer_required=False,
        current_source_check_required=False,
        reason="Within freshness cadence; attorney-review status remains separate.",
    )


def match_matter_route(
    matter: ResearchRecord,
    *,
    jurisdiction: str,
    license_name: str,
    remedy: str,
    actor: str,
    conduct: str,
    as_of: str,
) -> RouteMatchResult:
    """Refuse to call a memo an exact match when any routing dimension differs (#23)."""
    fm = matter.frontmatter
    mismatches: list[str] = []

    def _norm_list(val: YamlValue | None) -> set[str]:
        if isinstance(val, list):
            return {str(v).strip().lower() for v in val}
        return set()

    if jurisdiction.strip().lower() not in _norm_list(fm.get("jurisdictions")):
        mismatches.append(f"jurisdiction:{jurisdiction}")
    if license_name.strip().lower() not in _norm_list(fm.get("licenses")):
        mismatches.append(f"license:{license_name}")
    if remedy.strip().lower() not in _norm_list(fm.get("remedies")):
        mismatches.append(f"remedy:{remedy}")
    if actor.strip().lower() not in _norm_list(fm.get("actors")):
        mismatches.append(f"actor:{actor}")
    if conduct.strip().lower() not in _norm_list(fm.get("conduct")):
        mismatches.append(f"conduct:{conduct}")

    time_scope = fm.get("time_scope")
    query_date = _parse_iso_date(as_of)
    scope_date = _parse_iso_date(time_scope.get("as_of")) if isinstance(time_scope, dict) else None
    if query_date is None or scope_date is None or query_date > scope_date:
        mismatches.append(f"time_scope:{as_of}")

    return RouteMatchResult(exact_match=len(mismatches) == 0, mismatches=tuple(mismatches))


def retrieve_judicial_remedy_holdings(
    authorities: dict[str, ResearchRecord], *, topic: str
) -> list[PropositionHit]:
    """Return ONLY holding/awarded-relief propositions; never promote allegations/settlements."""
    hits: list[PropositionHit] = []
    topic_norm = topic.strip().lower()
    for aid, rec in sorted(authorities.items()):
        fm = rec.frontmatter
        raw_topics = fm.get("topics")
        topics = (
            [str(t).strip().lower() for t in raw_topics] if isinstance(raw_topics, list) else []
        )
        if topic_norm not in topics:
            continue
        if fm.get("authority_type") != "case":
            continue
        if fm.get("precedential_weight") in {"none-allegation", "none-settlement"}:
            continue
        props = fm.get("propositions")
        if not isinstance(props, list):
            continue
        for item in props:
            if not isinstance(item, dict):
                continue
            treatment = str(item.get("treatment", "")).strip()
            if treatment in {"holding", "awarded-relief"}:
                hits.append(
                    PropositionHit(
                        authority_id=aid,
                        proposition_id=str(item.get("id", "")),
                        treatment=treatment,
                        text=str(item.get("text", "")),
                        pinpoint=str(item.get("pinpoint", "")),
                        jurisdiction=str(item.get("jurisdiction", "")),
                        limit=str(item.get("limit", "")),
                    )
                )
    return hits


def rank_authorities_by_layer(
    cards: list[ResearchRecord],
) -> dict[str, list[ResearchRecord]]:
    """Separate operative law, license text, judicial precedent, and guidance (#27)."""
    layers: dict[str, list[ResearchRecord]] = {
        "operative_law": [],
        "license_text": [],
        "judicial_authority": [],
        "guidance_and_non_adjudicated": [],
    }
    for card in cards:
        effect = str(card.frontmatter.get("legal_effect", "")).strip()
        if effect in {"operative-statute", "court-rule"}:
            layers["operative_law"].append(card)
        elif effect == "license-text":
            layers["license_text"].append(card)
        elif effect == "judicial-authority":
            layers["judicial_authority"].append(card)
        else:
            layers["guidance_and_non_adjudicated"].append(card)

    layers["operative_law"].sort(
        key=lambda c: (0 if c.frontmatter.get("legal_effect") == "operative-statute" else 1, c.id)
    )
    layers["license_text"].sort(key=lambda c: c.id)
    layers["judicial_authority"].sort(
        key=lambda c: (
            WEIGHT_RANK.get(str(c.frontmatter.get("precedential_weight", "")), 99),
            c.id,
        )
    )
    layers["guidance_and_non_adjudicated"].sort(key=lambda c: c.id)
    return layers


def _validate_freshness_fields(path: Path, fm: Frontmatter) -> list[str]:
    errors: list[str] = []
    fclass = fm.get("freshness_class")
    if not isinstance(fclass, str) or fclass not in FRESHNESS_CADENCE_DAYS:
        errors.append(f"{path}: invalid or missing freshness_class={fclass!r}")
    review_due = fm.get("review_due")
    if not isinstance(review_due, str) or (
        review_due != "recheck-required" and _parse_iso_date(review_due) is None
    ):
        errors.append(f"{path}: invalid or missing review_due={review_due!r}")
    pending_docket = fm.get("pending_docket")
    if not isinstance(pending_docket, bool):
        errors.append(f"{path}: pending_docket must be boolean (got {pending_docket!r})")
    if fclass == "pending-docket" and pending_docket is not True:
        errors.append(f"{path}: freshness_class=pending-docket requires pending_docket: true")
    if _parse_iso_date(fm.get("last_verified")) is None:
        errors.append(f"{path}: invalid or missing last_verified={fm.get('last_verified')!r}")
    return errors


def validate_matter_record(path: Path, fm: Frontmatter) -> list[str]:
    errors: list[str] = []
    mid = str(fm.get("id", "")).strip()
    if not MATTER_ID_RE.match(mid):
        errors.append(f"{path}: invalid matter id={mid!r}")
    if fm.get("research_status") not in RESEARCH_STATUSES:
        errors.append(f"{path}: invalid research_status={fm.get('research_status')!r}")
    if fm.get("legal_review") not in LEGAL_REVIEW_STATUSES:
        errors.append(f"{path}: invalid legal_review={fm.get('legal_review')!r}")

    # #23: doctrines, remedies, time_scope
    doctrines = fm.get("doctrines")
    if not isinstance(doctrines, list) or not doctrines:
        errors.append(f"{path}: missing non-empty doctrines list (#23)")
    else:
        seen_d: set[str] = set()
        for d in doctrines:
            ds = str(d).strip()
            if ds not in CONTROLLED_DOCTRINES:
                errors.append(f"{path}: unknown doctrine {ds!r} (#23)")
            if ds in seen_d:
                errors.append(f"{path}: duplicate doctrine {ds!r} (#23)")
            seen_d.add(ds)

    remedies = fm.get("remedies")
    if not isinstance(remedies, list) or not remedies:
        errors.append(f"{path}: missing non-empty remedies list (#23)")
    else:
        seen_r: set[str] = set()
        for r in remedies:
            rs = str(r).strip()
            if rs not in CONTROLLED_REMEDIES:
                errors.append(f"{path}: unknown remedy {rs!r} (#23)")
            if rs in seen_r:
                errors.append(f"{path}: duplicate remedy {rs!r} (#23)")
            seen_r.add(rs)
        if "none-threshold" in seen_r and len(seen_r) > 1:
            errors.append(
                f"{path}: incompatible remedies encoding: "
                + f"none-threshold combined with {sorted(seen_r)}"
            )

    time_scope = fm.get("time_scope")
    if not isinstance(time_scope, dict):
        errors.append(f"{path}: missing structured time_scope mapping (#23)")
    else:
        if _parse_iso_date(time_scope.get("as_of")) is None:
            errors.append(f"{path}: time_scope.as_of must be YYYY-MM-DD (#23)")
        for req_k in ("license_versions", "authority_window"):
            val = time_scope.get(req_k)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{path}: time_scope.{req_k} must be a non-empty string (#23)")

    errors.extend(_validate_freshness_fields(path, fm))
    return errors


def validate_authority_record(path: Path, fm: Frontmatter) -> list[str]:
    errors: list[str] = []
    aid = str(fm.get("id", "")).strip()
    if not AUTHORITY_ID_RE.match(aid):
        errors.append(f"{path}: invalid authority id={aid!r}")

    atype = str(fm.get("authority_type", "")).strip()
    if atype not in AUTHORITY_TYPES:
        errors.append(f"{path}: invalid authority_type={atype!r}")

    posture = str(fm.get("procedural_posture", "")).strip()
    if posture not in CASE_POSTURES:
        errors.append(f"{path}: invalid procedural_posture={posture!r}")

    weight = str(fm.get("precedential_weight", "")).strip()
    if weight not in CASE_PRECEDENTIAL_WEIGHTS:
        errors.append(f"{path}: invalid precedential_weight={weight!r}")

    # #27: separate non-case legal_effect from case-style precedential_weight
    legal_effect = str(fm.get("legal_effect", "")).strip()
    if legal_effect not in CONTROLLED_LEGAL_EFFECTS:
        errors.append(f"{path}: invalid or missing legal_effect={legal_effect!r} (#27)")

    if atype != "case":
        if atype == "settlement":
            if weight != "none-settlement":
                errors.append(
                    f"{path}: settlement card must use precedential_weight=none-settlement (#27)"
                )
            if legal_effect != "settlement-record":
                errors.append(
                    f"{path}: settlement card must use legal_effect=settlement-record (#27)"
                )
        else:
            if weight in FORBIDDEN_NON_CASE_WEIGHTS or weight != "not-applicable":
                errors.append(
                    f"{path}: non-case authority ({atype}) must use "
                    + f"precedential_weight=not-applicable, got {weight!r} (#27)"
                )
            if posture != "not-applicable":
                errors.append(
                    f"{path}: non-case authority ({atype}) must use "
                    + f"procedural_posture=not-applicable, got {posture!r}"
                )
    else:
        if posture == "not-applicable":
            errors.append(f"{path}: case authority cannot use procedural_posture=not-applicable")
        if weight == "not-applicable":
            errors.append(f"{path}: case authority cannot use precedential_weight=not-applicable")

    # #24: structured proposition treatment for high-risk cards and any card defining propositions
    status = str(fm.get("authority_status", "")).strip().lower()
    is_high_risk = (
        atype == "settlement" or posture in HIGH_RISK_POSTURES or "pending" in status
    )
    props = fm.get("propositions")
    if is_high_risk and (not isinstance(props, list) or not props):
        errors.append(f"{path}: high-risk authority card must define structured propositions (#24)")
    if props is not None:
        if not isinstance(props, list):
            errors.append(f"{path}: propositions must be a list (#24)")
        else:
            seen_pids: set[str] = set()
            for idx, prop in enumerate(props, 1):
                if not isinstance(prop, dict):
                    errors.append(f"{path}: proposition #{idx} must be a mapping (#24)")
                    continue
                pid = str(prop.get("id", "")).strip()
                if not pid or pid in seen_pids:
                    errors.append(f"{path}: proposition #{idx} invalid or duplicate id={pid!r}")
                seen_pids.add(pid)
                treatment = str(prop.get("treatment", "")).strip()
                if treatment not in PROPOSITION_TREATMENTS:
                    errors.append(
                        f"{path}: proposition {pid or idx} invalid treatment={treatment!r} (#24)"
                    )
                for req_k in ("text", "pinpoint", "jurisdiction", "limit"):
                    v = prop.get(req_k)
                    if not isinstance(v, str) or not v.strip():
                        errors.append(
                            f"{path}: proposition {pid or idx} missing non-empty {req_k} (#24)"
                        )
                if weight in {"none-allegation", "none-settlement"} and treatment in {
                    "holding",
                    "awarded-relief",
                }:
                    errors.append(
                        f"{path}: {weight} card cannot mark proposition {pid} as {treatment!r}"
                    )

    errors.extend(_validate_freshness_fields(path, fm))
    return errors


def _parse_index_table(index_path: Path, id_re: re.Pattern[str]) -> dict[str, list[str]]:
    rows: dict[str, list[str]] = {}
    for line in index_path.read_text(encoding="utf8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and id_re.match(cells[0]):
            rows[cells[0]] = cells
    return rows


def _check_local_links(md_files: list[Path]) -> list[str]:
    errors: list[str] = []
    for md in md_files:
        text = md.read_text(encoding="utf8")
        for match in MD_LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(
                ("http://", "https://", "mailto:", "#", "file://")
            ):
                continue
            rel_path = target.split("#", 1)[0]
            if not rel_path:
                continue
            resolved = (md.parent / rel_path).resolve()
            if not resolved.exists():
                errors.append(f"{md}: broken local link ({target})")
    return errors


def validate_corpus(
    research_dir: Path = DEFAULT_RESEARCH_DIR,
    *,
    review_packet: Path | None = None,
) -> list[str]:
    """Run all deterministic corpus integrity, metadata, link, and index checks."""
    errors: list[str] = []

    # Load and detect duplicate IDs
    matter_paths = sorted((research_dir / "matters").rglob("*.md"))
    matters: dict[str, ResearchRecord] = {}
    for path in matter_paths:
        fm, body = parse_frontmatter(path.read_text(encoding="utf8"), path)
        mid = str(fm.get("id", "")).strip()
        if mid in matters:
            errors.append(f"Duplicate matter id {mid}: {matters[mid].path} and {path}")
        matters[mid] = ResearchRecord(id=mid, path=path, frontmatter=fm, body=body)
        errors.extend(validate_matter_record(path, fm))

    auth_paths = sorted(
        p for p in (research_dir / "authorities").rglob("*.md") if p.name != "INDEX.md"
    )
    authorities: dict[str, ResearchRecord] = {}
    for path in auth_paths:
        fm, body = parse_frontmatter(path.read_text(encoding="utf8"), path)
        aid = str(fm.get("id", "")).strip()
        if aid in authorities:
            errors.append(f"Duplicate authority id {aid}: {authorities[aid].path} and {path}")
        authorities[aid] = ResearchRecord(id=aid, path=path, frontmatter=fm, body=body)
        errors.extend(validate_authority_record(path, fm))

    # #26: Reciprocal related_matter_ids + valid targets
    for mid, rec in sorted(matters.items()):
        rels = rec.frontmatter.get("related_matter_ids", [])
        if not isinstance(rels, list):
            errors.append(f"{rec.path}: related_matter_ids must be a list")
            continue
        seen_rel: set[str] = set()
        for target in rels:
            ts = str(target).strip()
            if ts == mid:
                errors.append(f"{rec.path}: self-link in related_matter_ids ({mid})")
            if ts in seen_rel:
                errors.append(f"{rec.path}: duplicate related_matter_ids entry ({ts})")
            seen_rel.add(ts)
            if ts not in matters:
                errors.append(f"{rec.path}: missing related_matter_ids target ({ts})")
            else:
                rev = matters[ts].frontmatter.get("related_matter_ids", [])
                if not isinstance(rev, list) or mid not in rev:
                    errors.append(
                        f"{rec.path}: asymmetric related_matter_ids edge {mid} -> {ts} (#26)"
                    )
        sups = rec.frontmatter.get("supersedes", [])
        if isinstance(sups, list):
            for sup in sups:
                ss = str(sup).strip()
                if ss not in matters:
                    errors.append(f"{rec.path}: missing supersedes target ({ss})")

    for aid, rec in sorted(authorities.items()):
        rels = rec.frontmatter.get("related_matter_ids", [])
        if not isinstance(rels, list):
            errors.append(f"{rec.path}: related_matter_ids must be a list")
            continue
        for target in rels:
            ts = str(target).strip()
            if ts not in matters:
                errors.append(f"{rec.path}: authority {aid} links to missing matter {ts}")

    # #26 + #22: Canonical index parity and review_due surfacing
    matter_index_path = research_dir / "INDEX.md"
    matter_rows = _parse_index_table(matter_index_path, MATTER_ID_RE)
    for mid, rec in sorted(matters.items()):
        if mid not in matter_rows:
            errors.append(f"{matter_index_path}: unindexed matter {mid}")
        else:
            due = str(rec.frontmatter.get("review_due", ""))
            if due not in matter_rows[mid]:
                errors.append(
                    f"{matter_index_path}: {mid} review_due ({due}) not surfaced in index row"
                )
    errors.extend(
        f"{matter_index_path}: index references nonexistent matter {mid}"
        for mid in sorted(set(matter_rows) - set(matters))
    )

    auth_index_path = research_dir / "authorities/INDEX.md"
    auth_rows = _parse_index_table(auth_index_path, AUTHORITY_ID_RE)
    for aid, rec in sorted(authorities.items()):
        if aid not in auth_rows:
            errors.append(f"{auth_index_path}: unindexed authority {aid}")
        else:
            due = str(rec.frontmatter.get("review_due", ""))
            if due not in auth_rows[aid]:
                errors.append(
                    f"{auth_index_path}: {aid} review_due ({due}) not surfaced in index row"
                )
    errors.extend(
        f"{auth_index_path}: index references nonexistent authority {aid}"
        for aid in sorted(set(auth_rows) - set(authorities))
    )

    # #26: Contradictory integration-state check in COVERAGE.md
    coverage_path = research_dir / "COVERAGE.md"
    if coverage_path.is_file():
        cov_text = coverage_path.read_text(encoding="utf8").lower()
        if "pending integration" in cov_text and (
            "integration is complete" in cov_text or "completed case-gap audit" in cov_text
        ):
            errors.append(
                f"{coverage_path}: contradictory integration state "
                + "('pending integration' alongside completed integration)"
            )

    # Link integrity across docs/research/ and optionally generated/REVIEW-PACKET.md
    md_files = sorted(research_dir.rglob("*.md"))
    if review_packet is not None and review_packet.is_file():
        md_files.append(review_packet)
    errors.extend(_check_local_links(md_files))

    return errors


class _ResearchArgs(argparse.Namespace):
    def __init__(self) -> None:
        super().__init__()
        self.research_dir: Path = DEFAULT_RESEARCH_DIR
        self.as_of: str = date.today().isoformat()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate docs/research/ governance invariants.")
    _ = parser.add_argument(
        "--research-dir",
        type=Path,
        default=DEFAULT_RESEARCH_DIR,
        help="Path to docs/research directory",
    )
    _ = parser.add_argument(
        "--as-of",
        default=date.today().isoformat(),
        help="ISO date (YYYY-MM-DD) used to report freshness/overdue counts",
    )
    args = parser.parse_args(argv, namespace=_ResearchArgs())
    as_of = _parse_iso_date(args.as_of)
    if as_of is None:
        print(f"ERROR: invalid --as-of date {args.as_of!r}", file=sys.stderr)
        return 2

    review_packet = ROOT / "generated/REVIEW-PACKET.md"
    errors = validate_corpus(args.research_dir, review_packet=review_packet)
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        print(f"FAIL: {len(errors)} research corpus validation error(s)", file=sys.stderr)
        return 1

    matters = load_matters(args.research_dir)
    authorities = load_authorities(args.research_dir)
    overdue_matters = [
        mid
        for mid, rec in sorted(matters.items())
        if assess_freshness(rec.frontmatter, as_of=as_of).qualified_answer_required
    ]
    overdue_auth = [
        aid
        for aid, rec in sorted(authorities.items())
        if assess_freshness(rec.frontmatter, as_of=as_of).qualified_answer_required
    ]
    print(
        f"PASS docs/research/ validation: {len(matters)} matters, {len(authorities)} authorities, "
        + "0 schema/graph/link errors "
        + f"(qualified-answer/recheck flags as of {as_of.isoformat()}: "
        + f"{len(overdue_matters)} matters, {len(overdue_auth)} authorities)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
