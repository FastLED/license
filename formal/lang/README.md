# `.flaw` — Compilable Legal Logic Language

`formal/lang/` implements a declarative, strongly typed legal specification
language (`.flaw`) that compiles from a **single verified AST** into **two
independent targets**:

1. **Verified Lean 4 semantics (`formal/lang/lean_backend.py`)** — emits a
   standalone Lean 4 module (`Book.Compiled`) with machine-checked `rfl` /
   `decide` proofs (`compiledRoundTrips`, `compiledMatchesRC3`,
   `compiledEncodesRC3`), zero `sorry`, and zero new axioms.
2. **Idiomatic human legalese (`formal/lang/legalese.py`)** — synthesizes
   complete, court-legible English operative clauses directly from typed AST
   fields (no prose templates copied from RC3), paired with a strict reverse
   decompiler proving `decompile(compile(ast)) == ast` for RC3 and for custom
   edited `.flaw` programs alike.

## Usage (`uv run --script`, zero bash)

```sh
# Full verification: parse, validate, compile Lean 4 proofs, round-trip legalese,
# and verify all 41 single-field semantic mutations are rejected by Lean
uv run --script formal/compile.py --check

# Regenerate generated/COMPILED-LEGALESE.md
uv run --script formal/compile.py --write

# Compile any .flaw file (including custom policy edits) into idiomatic legalese
uv run --script formal/compile.py --emit-legalese formal/lang/rc3.flaw

# Emit the generated Lean 4 module
uv run --script formal/compile.py --emit-lean formal/lang/rc3.flaw

# Inspect source AST, compiled legalese, and Lean theorem side-by-side
uv run --script formal/compile.py --explain 11.3(a)

# Run only the 41-field mutation suite
uv run --script formal/compile.py --mutate-test
```

## Relationship to Pinned RC3

- `formal/lang/rc3.flaw` encodes all 20 operative sections (41 typed semantic
  parameters) of RC3.
- Its compiled slots reproduce the frozen RC3 `generated/LICENSE` byte-for-byte
  (`SHA-256 c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67`).
- Editing any field in a custom `.flaw` copy (for example `cure_days: 45` or
  `ownership_percent: 51`) compiles brand-new grammatical legal English and a
  matching Lean 4 `Book.Compiled` module without touching frozen RC3.
