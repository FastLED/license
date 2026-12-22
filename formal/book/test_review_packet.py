"""RED -> GREEN tests for the compiled Attorney Review Packet and human blind-reading protocol."""

from pathlib import Path

from formal.book.editions import EDITIONS, build_edition
from formal.book.grammar import WORDS

CANONICAL = {name: next(iter(values)) for name, values in WORDS.items()}


def test_review_packet_contains_redlines_dossier_and_open_counsel_tensions() -> None:
    from formal.book.review_packet import render_review_packet

    rc3 = build_edition(EDITIONS["rc3"], CANONICAL)
    rc4 = build_edition(EDITIONS["rc4-draft"], CANONICAL)
    packet = render_review_packet(rc3, rc4)

    # Explicit non-approval watermark preserving LEGAL-REVIEW.md / #61 / #44 boundaries.
    assert "PENDING" in packet
    assert "LEGAL-REVIEW.md" in packet
    assert "does not constitute legal advice or attorney approval" in packet.lower()

    # Exact section-aligned MPL-2.0 -> RC3 -> rc4-draft redline summary.
    assert "## 1. Section-aligned redline from MPL-2.0" in packet
    assert "MPL-2.0.txt" in packet
    for sec in ("Section 1", "Section 2", "Section 3", "Section 5", "Section 10", "Section 11"):
        assert sec in packet
    assert "```diff" in packet

    # Clause-by-clause dossier linking Lean proofs and paralegal-research/ matters.
    assert "## 2. Clause-by-clause review dossier" in packet
    assert "PR-0006" in packet and "PR-0010" in packet and "PR-0011" in packet

    # Consolidated open counsel decision ledger covering AUDIT.md / LEGAL-REVIEW / #30/#31/#38.
    assert "## 3. Open counsel decision ledger" in packet
    for tension in (
        "§2.7",
        "§5.1",
        "§11.3(d,e)",
        "§11.5",
        "Exhibit A",
        "#30",
        "#31",
        "#38",
        "Section 8",
    ):
        assert tension in packet, f"missing counsel tension {tension!r} in REVIEW-PACKET.md"


def test_human_audit_protocol_exists_and_does_not_fabricate_human_signoff() -> None:
    protocol = Path("formal/book/HUMAN-AUDIT.md")
    assert protocol.is_file(), "formal/book/HUMAN-AUDIT.md missing"
    text = protocol.read_text(encoding="utf8")
    assert "## Personas" in text
    assert "## Blinded scenarios" in text
    assert "## Scoring rubric" in text
    assert "## Recorded human passes" in text
    for case in ("Case A", "Case H", "Case I", "Case L"):
        assert case in text
    # Must honestly record pending human sign-off (never fabricated).
    assert "PENDING" in text
