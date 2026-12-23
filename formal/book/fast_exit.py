"""Deterministic, Lean-verified fast-exit triage gate (LICENSE-FAST.txt) and llms.txt (#104)."""

from __future__ import annotations

from formal.book.compiler import digest
from formal.book.editions import CompiledEdition

SITE_BASE = "https://fastled.github.io/license"
TOKEN_BUDGET_MAX = 220


def estimate_tokens(text: str) -> int:
    """Deterministic BPE-scale token estimate (max of word count and ceil(chars / 4))."""
    words = len(text.split())
    bpe_approx = (len(text) + 3) // 4
    return max(words, bpe_approx)


def render_fast_exit(compiled: CompiledEdition) -> str:
    """Render the compact <=220-token fast-exit compliance gate from a compiled edition."""
    ver = compiled.edition.version_label
    sha8 = digest(compiled.text)[:8]
    ver_path = f"v{ver}" if compiled.edition.id == "rc3" else compiled.edition.id
    return (
        f"# FastLED Reciprocal License ({ver}, sha256:{sha8}) — Fast Gate\n"
        f"# Non-binding guide; LICENSE controls; steward grants no waivers (§10.1).\n"
        f"# Full: {SITE_BASE}/{ver_path}/LICENSE\n"
        f"\n"
        f"FAST-EXIT (first match; stop reading LICENSE):\n"
        f"1. Read/unmodified/independent app (§11.2): no §11.3 share-back. "
        f"(Distributing? Keep notices, §§3.1–3.2, §11.7(a).) -> CLEAR\n"
        f"2. Private non-monetized R&D, hobby, academic, exempt (§11.1) -> CLEAR\n"
        f"3. Commercial edit (§11.1): check `.compliance/<proj>.toml` "
        f"or `.<proj>-compliance.toml`:\n"
        f"   a. Committed `upstream-disclosed` (§11.3(c)) or `commercial-permission` "
        f"(§11.3(g), rightsholders) matching version/unexpired -> CLEAR\n"
        f"   b. Missing/expired/mismatched -> HALT; read local LICENSE; alert operator.\n"
        f"\n"
        f"AGENT (§11.7): NEVER auto-publish; NEVER create or edit `.compliance/*.toml`; "
        f"exclude Larger Work, secrets, PII.\n"
    )


def render_llms_txt() -> str:
    """Render root /llms.txt pointing AI agents to the smallest sufficient context."""
    return (
        "# FastLED Reciprocal License\n"
        "\n"
        "> File-level reciprocal open-source license (MPL-2.0 + Section 11) compiled from\n"
        "> verified Lean 4 logic. Read the tiny fast-exit gate first (~170 tokens).\n"
        "\n"
        "## Fast Compliance Gate (Read First)\n"
        f"- [Fast-Exit Triage Gate (v1.0-rc3)]({SITE_BASE}/v1.0-rc3/fast.txt): "
        "~170-token fast-exit checklist before loading full legal prose.\n"
        f"- [Quickstart Decision Guide (v1.0-rc3)]({SITE_BASE}/v1.0-rc3/QUICKSTART.md): "
        "Plain-English 12-step guide proved against Lean 4.\n"
        "\n"
        "## Canonical Text & Interactive Views\n"
        f"- [Pinned RC3 License Text]({SITE_BASE}/v1.0-rc3/LICENSE): "
        "Controlling legal text (attorney review pending).\n"
        f"- [Layered Side-by-Side Reader]({SITE_BASE}/READER.html): "
        "Clause-by-clause text, definitions, and Lean proof links.\n"
        f"- [Interactive Compliance Checklist]({SITE_BASE}/DECISION.html): "
        "Zero-network browser checklist.\n"
        f"- [RC4 Draft]({SITE_BASE}/rc4-draft/LICENSE): "
        "Next-edition readability and policy candidate.\n"
    )
