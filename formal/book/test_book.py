from dataclasses import replace
from pathlib import Path

import pytest

from formal.book.compiler import assemble, load, recover, verify, write_or_check
from formal.book.grammar import WORDS

CANONICAL = {name: next(iter(values)) for name, values in WORDS.items()}


def test_full() -> None:
    book = load()
    text = assemble(book, CANONICAL)
    assert text.encode() == Path("LICENSE").read_bytes()
    assert recover(book, text) == CANONICAL
    assert verify(book, text) == 171
    assert "Assessment instruction" not in text


def test_inventory() -> None:
    book = load()
    for key in ["11.3(c)(ii)", "B", "1.14(b)", "C.5"]:
        target = next(i for i, node in enumerate(book) if node.key == key)
        for new in ([], [book[target], book[target]]):
            bad = book[:target] + new + book[target + 1 :]
            with pytest.raises(ValueError):
                verify(bad, assemble(bad, CANONICAL))
    with pytest.raises(ValueError):
        verify(book[::-1], assemble(book[::-1], CANONICAL))
    for bad in ("{{unknown}}", "{{ref:99.99}}", "{{must"):
        with pytest.raises(ValueError):
            assemble([book[0], replace(book[1], body=bad), *book[2:]], CANONICAL)


def test_freshness(tmp_path: Path) -> None:
    page = tmp_path / "LICENSE"
    with pytest.raises(ValueError):
        write_or_check(page, "text", False)
    write_or_check(page, "text", True)
    write_or_check(page, "text", False)
    page.write_text("changed")
    with pytest.raises(ValueError):
        write_or_check(page, "text", False)
    assert page.read_text() == "changed"


@pytest.mark.parametrize(
    "old,new",
    [
        ("informational only", "binding"),
        ('control" means (a)', 'control" requires both (a)'),
        ("1.0-rc3 only", "1.0-rc3 or later"),
        ("royalty-free", "royalty-bearing"),
        ("neither is a", "each is a"),
        ("cost of distribution", "price of the product"),
        ("statute, judicial order, or regulation", "private agreement"),
        ("first, non-willful", "repeat, willful"),
        ("counter-claims, and cross-claims", "cross-claims"),
        ("*  6. Disclaimer", "   6. Disclaimer"),
        ("without warranty of any kind", "with a warranty"),
        ("including negligence", "excluding negligence"),
        ("where the defendant", "where the plaintiff"),
        ("do not create an", "create an"),
        ("text-publication and versioning role only", "licensing role"),
        ("for that version\n    (measured", "for any version\n    (measured"),
        ("only if,\n    on or before", "if,\n    on or before"),
        ("(ii) Public fork.", "(ii) Public fork with mandatory upstream receipt."),
        ("must not intentionally withdraw", "may intentionally withdraw"),
        ("through another compliant mechanism", "in a private archive"),
        ("or after a willful violation", "and after a willful violation"),
        ("for those acts, or by", "for all acts, or by"),
        ("They do not withdraw", "They withdraw"),
        ("truthful, non-misleading", "promotional"),
        ("wherever its terms conflict", "whether or not its terms conflict"),
        ("Section 11.7(a)", "Section 11.8(a)"),
        ("<public pull-request or issue URL>", "<private URL>"),
        ('"Incompatible With Secondary Licenses" Notice', "Optional Notice"),
        ("must ask its operator", "need not ask its operator"),
        ("without authorization.\n", ""),
    ],
)
def test_editorial_mutation(old: str, new: str) -> None:
    book = load()
    text = assemble(book, CANONICAL)
    changed = text.replace(old, new, 1)
    assert changed != text
    try:
        recovered = recover(book, changed)
    except ValueError:
        pass
    else:
        assert recovered != CANONICAL
    with pytest.raises(ValueError):
        verify(book, changed)


@pytest.mark.parametrize("key", WORDS)
def test_alternate(key: str) -> None:
    book = load()
    alternate = CANONICAL | {key: list(WORDS[key])[1]}
    changed = assemble(book, alternate)
    assert recover(book, changed) == alternate
    with pytest.raises(ValueError):
        verify(book, changed)


def test_missing_exhibit() -> None:
    book = [node for node in load() if not node.key.startswith("C")]
    with pytest.raises(ValueError):
        verify(book, assemble(book, CANONICAL))


def test_moved_sentence() -> None:
    book = load()
    text = assemble(book, CANONICAL)
    merged = replace(book[1], body=book[1].body + book[2].body[0])
    shifted = replace(book[2], body=book[2].body[1:])
    bad = [book[0], merged, shifted, *book[3:]]
    assert assemble(bad, CANONICAL) == text
    with pytest.raises(ValueError, match="ownership"):
        verify(bad, text)


def test_collective_exhibits() -> None:
    from formal.book.compiler import references

    assert references("9.agreement", "Exhibits A through C") == ["A", "B", "C"]
    assert references("guide", "the Exhibits") == ["A", "B", "C"]


def test_preview_group() -> None:
    from formal.book.compiler import preview

    partial = preview("exhibits", CANONICAL)
    assert partial.startswith("INCOMPLETE PREVIEW")
    assert "Exhibit B -" in partial and "Exhibit C -" in partial
    assert "1. Definitions" not in partial
    with pytest.raises(ValueError):
        preview("../LICENSE", CANONICAL)


@pytest.mark.parametrize("target,field,bad", [
    ("inventory.tsv", 1, "exhibits"),
    ("inventory.tsv", 2, "term"),
    ("inventory.tsv", 3, "track"),
    ("rc3_golden.tsv", 1, "0" * 64),
])
def test_bad_inventory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, target: str, field: int, bad: str
) -> None:
    from formal.book import compiler

    book = load()
    text = assemble(book, CANONICAL)
    for name in ("inventory.tsv", "rc3_golden.tsv"):
        lines = (compiler.ROOT / name).read_text(encoding="utf8").splitlines()
        if name == target:
            entry = lines[0].split("\t")
            entry[field] = bad
            lines[0] = "\t".join(entry)
        (tmp_path / name).write_text("\n".join(lines) + "\n", encoding="utf8")
    monkeypatch.setattr(compiler, "ROOT", tmp_path)
    with pytest.raises(ValueError):
        verify(book, text)


def test_independent_assembly(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from formal.book import compiler
    from formal.book.compiler import PIN, digest

    monkeypatch.setattr(compiler, "ROOT", compiler.ROOT.resolve())
    monkeypatch.chdir(tmp_path)
    assert not Path("LICENSE").exists()
    assert digest(assemble(load(), CANONICAL)) == PIN


def test_dangling_reference() -> None:
    book = load()
    node = next(n for n in book if n.key == "11.3(a)")
    bad = replace(node, body=node.body.replace("{{ref:11.3(f)}}", "{{ref:11.9}}"))
    with pytest.raises(ValueError, match=r"11\.9.*11\.3\(a\).*clauses/reciprocity\.md#L"):
        assemble([bad if n == node else n for n in book], CANONICAL)


def test_rule_words_have_no_layout_whitespace() -> None:
    for slot, choices in WORDS.items():
        for variant, phrase in choices.items():
            assert "\n" not in phrase, f"{slot}.{variant} embeds a layout newline"
            assert "  " not in phrase, f"{slot}.{variant} embeds layout indentation"


def test_multiline_clause_parser_diagnostics(tmp_path: Path) -> None:
    from formal.book.compiler import parse_clause_file

    bad_header = tmp_path / "bad.md"
    bad_header.write_text("## bad header\nBody.\n", encoding="utf8")
    with pytest.raises(ValueError, match="bad\\.md:1"):
        parse_clause_file(bad_header, "bad")

    dup = tmp_path / "dup.md"
    dup.write_text("## [1.1] term\nFirst.\n\n## [1.1] term\nSecond.\n", encoding="utf8")
    with pytest.raises(ValueError, match="1\\.1.*dup\\.md:4"):
        parse_clause_file(dup, "dup")

    bad_role = tmp_path / "role.md"
    bad_role.write_text("## [1.1] bogus\nBody.\n", encoding="utf8")
    with pytest.raises(ValueError, match="1\\.1.*role\\.md:1"):
        parse_clause_file(bad_role, "role")


def test_semantic_spans_do_not_require_manual_offsets() -> None:
    from formal.book.compiler import compute_spans, verify_structure

    book = load()
    first_term = next(i for i, n in enumerate(book) if n.key == "1.1")
    edited = list(book)
    edited[first_term] = replace(
        book[first_term],
        body=book[first_term].body.replace("individual", "natural person"),
    )
    text = assemble(edited, CANONICAL)
    spans = compute_spans(edited, CANONICAL)
    assert len(spans) == len(edited)
    assert spans[-1].end == len(text)
    assert verify_structure(edited, text, CANONICAL) == len(edited)
    for node, span in zip(edited, spans, strict=True):
        assert text[span.start : span.end] == span.text
        assert span.key == node.key


@pytest.mark.parametrize(
    "slot,alt_key",
    [
        ("patent_removed", "retained"),
        ("patent_combo", "even"),
        ("patent_absent", "present"),
        ("source_restrict", "may"),
        ("exec_rights", "may"),
        ("notice_alter", "may"),
        ("impossibility_nda", "is"),
        ("repeat_writing", "even_if"),
        ("patent_defenses", "including"),
        ("patent_scope_term", "sued_only"),
        ("incompat_attach", "may"),
        ("exclusions_polarity", "are"),
        ("service_material", "touches"),
        ("internal_material", "touches"),
        ("funding_material", "touches"),
        ("cond_polarity", "if"),
        ("patch_desc", "optional"),
        ("fallback_guard", "permits"),
        ("withdraw_prohibit", "may"),
        ("agent_confirm", "optional"),
        ("agent_secrets", "publish"),
    ],
)
def test_normative_ir_slots_roundtrip_without_rc3_oracle(slot: str, alt_key: str) -> None:
    """Every operative clause compiles from and recovers into Lean IR without the RC3 oracle."""
    assert slot in WORDS, f"operative rule {slot!r} is not yet modeled as a Lean normative slot"
    book = load()
    mutated_rules = CANONICAL | {slot: alt_key}
    mutated_text = assemble(book, mutated_rules, rc3_layout=False)
    recovered = recover(book, mutated_text, rc3_layout=False)
    assert recovered == mutated_rules
    assert recovered[slot] != CANONICAL[slot]


