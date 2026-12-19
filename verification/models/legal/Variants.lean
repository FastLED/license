-- Independent checks on the three editorial changes. Only the selected
-- clauses are exercised. Dates below are local calendar day numbers.
import Model

open Verdict

def alteredA (eligible elected incompatible : Bool) :=
  consistency (eligible && elected && incompatible) true conflict
-- For A the positive proposition means "the elected license displaces
-- this restriction". The edited sentence forbids displacement.
example : query 26 1 1 1 0 0 = silent ∧ alteredA true true true = conflict := by decide
example : alteredA true false true = live := by decide

def onTime (latest : Bool) (first last published : Nat) :=
  decide (published ≤ if latest then last else first)
example : onTime false 1 3 2 = false ∧ onTime true 1 3 2 = true := by decide
example : onTime false 1 1 2 = onTime true 1 1 2 := by decide

def alteredC (modified material internalPaid retired : Bool) :=
  duty (modified && material && internalPaid && !retired)
example : query 23 1 1 1 1 0 = norm .obligatory ∧
    alteredC true true true true = silent := by decide
example : alteredC true true true false = norm .obligatory := by decide
