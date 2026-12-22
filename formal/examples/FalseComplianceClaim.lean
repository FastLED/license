/-
  Negative demonstration: what happens when someone claims a non-compliant
  commercial release is `.clear` (compliant).

  Lean 4 refuses to compile this file because the claim contradicts the
  license contract in `Reciprocity.lean`:
    uv run --script formal/cli.py check-scenario formal/examples/FalseComplianceClaim.lean
  (Exits 1 with Lean's counterexample diagnostic; pass `--expect-fail` to assert rejection.)
-/
import Reciprocity

open RC3

def shippedWithoutPublicSource : Release := {
  version := 7
  work := .modified
  events := [{ version := 7, day := 20, activity := .sale }]
  reports := []
}

-- FALSE CLAIM: Lean 4 rejects this at compile time (`is false`)!
theorem false_claim_private_sale_is_compliant :
    assess shippedWithoutPublicSource = .clear := by decide
