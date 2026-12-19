import Model

open Verdict
example : query 6 1 1 1 (-1) 0 = review := by decide
example : query 6 1 1 1 (-1) 1 = norm .obligatory := by decide
example : query 7 2 10 0 11 0 = violated := by decide
example : query 7 1 10 10 (-1) 0 = satisfied := by decide
example : query 8 0 10 2592010 0 0 = cured := by decide
example : query 8 0 10 2592011 0 0 = terminated := by decide
example : query 8 0 10 9 0 0 = terminated := by decide
example : query 8 0 (-1) 100 0 0 = violated := by decide
example : query 8 1 (-1) (-1) 1 0 = cured := by decide
example : query 12 1 (-1) 1 0 0 = norm .prohibited := by decide
example : query 12 2 (-1) 1 0 1 = norm .obligatory := by decide
example : query 13 1 1 1 0 0 = satisfied := by decide
example : query 14 1 0 0 0 0 = silent := by decide
example : query 22 1 0 0 0 0 = review := by decide
example : query 23 1 (-1) 1 1 0 = review := by decide
example : query 24 1 0 0 0 0 = review := by decide
example : query 28 (-1) 0 0 0 0 = norm .prohibited := by decide
#print axioms p1
#print axioms p2
#print axioms p3
#print axioms p4
#print axioms atDeadline
#print axioms nonvacuous
#print axioms impossible
#print axioms controls

theorem noEmbargo (lifted published : Int) :
    disclosure false lifted published = disclosure false 0 published := by
  simp [disclosure]

theorem releaseWindow (lifted published : Int) (h : 0 ≤ lifted) :
    disclosure true lifted published = satisfied ↔
      lifted ≤ published ∧ published ≤ lifted + 86400 := by
  simp [disclosure, duty, assess]
  repeat' split
  all_goals simp <;> omega

#print axioms noEmbargo
#print axioms releaseWindow
example : query 30 0 100 0 0 0 = satisfied := by decide
example : query 30 0 100 1 0 0 = violated := by decide
example : query 30 0 (-1) (-1) 0 0 = violated := by decide
example : query 30 1 (-1) (-1) 0 0 = norm .obligatory := by decide
example : query 30 1 (-1) 0 0 0 = norm .prohibited := by decide
example : query 30 1 10 (-1) 0 0 = violated := by decide
example : query 30 1 10 9 0 0 = norm .prohibited := by decide
example : query 30 1 10 10 0 0 = satisfied := by decide
example : query 30 1 10 86410 0 0 = satisfied := by decide
example : query 30 1 10 86411 0 0 = violated := by decide
