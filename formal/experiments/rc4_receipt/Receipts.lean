import Receipt

namespace Pilot

private def record : Receipt := {
  project := "demo", version := "tree7", recordId := "r1", acceptedAt := 100,
  fullSource := false, exactBase := true, complete := true, buildInfo := true,
  publicAccess := true, independent := true, authorized := true,
  backup := false, failed := false, queued := false, deliveredAt := some 100 }

private def sale : Act := {
  scope := .commercial, project := "demo", version := "tree7", firstSale := 100,
  asOf := 120, receipt := some record, available := true }

private def check (r : Receipt) := assess { sale with receipt := some r }

example : assess sale = ⟨true, .confirmed, true, .pass⟩ := by decide
example : (assess { sale with receipt := none }).verdict = .fail := by decide
example : (assess { sale with scope := .exempt, receipt := none }).verdict = .outside := by decide
example : (assess { sale with scope := .permitted, receipt := none }).verdict = .outside := by decide

-- A stale receipt for a previous release cannot cover the next sale.
example : (assess { sale with version := "tree8" }).verdict = .fail := by decide
example : (check { record with project := "other" }).verdict = .fail := by decide
example : (check { record with recordId := " " }).verdict = .fail := by decide
example : (check { record with independent := false }).verdict = .fail := by decide
example : (check { record with publicAccess := false }).verdict = .fail := by decide
example : (check { record with authorized := false }).verdict = .fail := by decide
example : (check { record with buildInfo := false }).verdict = .fail := by decide
example : (check { record with exactBase := false }).verdict = .fail := by decide
example : (check { record with fullSource := true, exactBase := false }).verdict = .pass := by decide
example : (check { record with fullSource := true, complete := false }).verdict = .fail := by decide

-- Seconds since midnight. Same calendar day, one second too late.
example : (check { record with acceptedAt := 101, deliveredAt := some 101 }).verdict = .fail := by decide
example : (check { record with deliveredAt := none }) = ⟨true, .absent, true, .fail⟩ := by decide
example : assess { sale with available := false } = ⟨true, .confirmed, false, .review⟩ := by decide

private def backup : Receipt :=
  { record with backup := true, failed := true, queued := true, deliveredAt := none }
example : check backup = ⟨true, .pending, true, .pending⟩ := by decide
example : (check { backup with acceptedAt := 101, deliveredAt := some 120 }).verdict = .fail := by decide
example : (check { backup with queued := false }).verdict = .fail := by decide
example : (check { backup with failed := false }).verdict = .fail := by decide
example : (check { backup with independent := false }).verdict = .fail := by decide
example : (check { backup with deliveredAt := some 120 }).verdict = .pass := by decide
example : (check { backup with deliveredAt := some 120, failed := false }).verdict = .fail := by decide

-- Official notification must reach the project on time. A documented
-- fallback may resolve later, but it cannot mask unavailable material.
example : (check { record with deliveredAt := some 101 }).verdict = .fail := by decide
example : (check { record with deliveredAt := none, queued := true }).verdict = .fail := by decide
example : (assess { sale with
    receipt := some { backup with deliveredAt := some 120 }
    available := false }).verdict = .review := by decide

private def valid (a : Act) := a.validate.toOption.isSome
example : valid sale = true := by decide
example : valid { sale with firstSale := 121 } = false := by decide
example : valid { sale with receipt := some { record with deliveredAt := some 99 } } = false := by decide
example : valid { sale with receipt := some { record with deliveredAt := some 121 } } = false := by decide
example : valid { sale with receipt := some { backup with acceptedAt := 121 } } = false := by decide

example : (check {record with recordId := "\u00a0"}).verdict = .fail := by decide
example : (assess {sale with project := "\u200b", receipt := some {record with project := "\u200b"}}).verdict = .fail := by decide
end Pilot
