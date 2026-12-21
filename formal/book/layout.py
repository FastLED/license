"""Edition-specific plain-text layout adapters kept separate from semantic rules."""

RC3_DELEGATED_PLAIN = ", or by a person or entity authorized to grant that permission"
RC3_DELEGATED_WRAPPED = ", or by a person or entity authorized to grant that\n    permission"


def format_rc3_logo(body: str) -> str:
    """Preserve RC3's historical ASCII-art trailing padding on lines 2–28."""
    lines: list[str] = []
    for i, line in enumerate(body.splitlines(), 1):
        width = 259 if i == 28 else 146 if 2 <= i <= 27 else 0
        lines.append(line.ljust(width))
    return "\n".join(lines) + "\n"


def format_rc3_rule(unit_key: str, rule_name: str, phrase: str) -> str:
    """Apply RC3's legacy line wrap for the delegated-authority clause only."""
    if unit_key == "11.3(g)" and rule_name == "delegated" and phrase == RC3_DELEGATED_PLAIN:
        return RC3_DELEGATED_WRAPPED
    return phrase
