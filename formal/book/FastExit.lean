import Guide

-- Lean 4 model of the compact LICENSE-FAST.txt triage gate (#104), proving total
-- equivalence with the 12-step decision guide (Book.Guide.walk) across all
-- rule parameters and all fact vectors — zero sorry, zero new axioms.
namespace Book.FastExit
open Book.Guide

-- Fast-exit triage gate mirroring LICENSE-FAST.txt:
--   Branch 1: unmodified / non-controlled / non-monetized -> skips §11.3 public share-back
--             (still enforces §§3.1-3.2 buyer source & §11.7(a) Exhibit C when distributing).
--   Branch 2: modified + controlled + monetized -> checks §11.6 / §11.3(g) / §11.3(a-e).
--   Always checks Exhibit C agent safety & §5.1 cure state.
def evalFastExit (p : Rules) (f : GuideFacts) : StepOutcome :=
  let reciprocity : StepOutcome :=
    if !f.modified || !f.controlled || !f.monetized then .clear
    else if f.secondaryDisplaced then .clear
    else match f.writtenPermission with
      | some true => .clear
      | none => .review
      | some false =>
        if !f.routeUsable || !f.timelyPublic then .violation
        else if f.stayedPublic || f.outsideLossWithinWindow then .clear
        else if p.normative.reciprocity.forbidsIntentionalWithdrawal then .violation
        else .clear
  let distribution : StepOutcome :=
    if !f.distributing then .clear
    else combineStep
      (if f.buyerSourceOk then .clear else .violation)
      (if f.exhibitCIntact || p.inclusion == .optional then .clear else .violation)
  let agentAndCure : StepOutcome :=
    combineStep
      (if f.agentSecretOrUnauth then .review else .clear)
      (match f.curedInTime with
        | none | some true => .clear
        | some false => .review)
  combineStep reciprocity (combineStep distribution agentAndCure)

private theorem combineStep_assoc (a b c : StepOutcome) :
    combineStep (combineStep a b) c = combineStep a (combineStep b c) := by
  cases a <;> cases b <;> cases c <;> rfl

private theorem combineStep_clear_left (a : StepOutcome) :
    combineStep .clear a = a := by
  cases a <;> rfl

private theorem combineStep_violation_left (a : StepOutcome) :
    combineStep .violation a = .violation := by
  cases a <;> rfl

private theorem combineStep_violation_right (a : StepOutcome) :
    combineStep a .violation = .violation := by
  cases a <;> rfl

-- Universal soundness & completeness: LICENSE-FAST.txt agrees with Book.Guide.walk
-- for every Rules configuration and every GuideFacts assignment.
theorem fastExit_eq_walk (p : Rules) (f : GuideFacts) :
    evalFastExit p f = Book.Guide.walk p f := by
  unfold evalFastExit Book.Guide.walk
  cases f.distributing <;>
    simp [combineStep_clear_left, combineStep_assoc] <;>
    cases f.curedInTime <;> rfl

-- Fast-exit Branch 1: unmodified, non-distributing, clean agent session is CLEAR.
theorem fastExit_unmodified_clear (f : GuideFacts)
    (hmod : f.modified = false) (hdist : f.distributing = false)
    (hagent : f.agentSecretOrUnauth = false) (hcure : f.curedInTime = none) :
    evalFastExit rc3 f = .clear := by
  simp [evalFastExit, hmod, hdist, hagent, hcure, combineStep_clear_left]

-- Fast-exit Branch 2: private non-monetized R&D (not distributing) is CLEAR.
theorem fastExit_private_rd_clear (f : GuideFacts)
    (hmon : f.monetized = false) (hdist : f.distributing = false)
    (hagent : f.agentSecretOrUnauth = false) (hcure : f.curedInTime = none) :
    evalFastExit rc3 f = .clear := by
  simp [evalFastExit, hmon, hdist, hagent, hcure, combineStep_clear_left]

-- Soundness guard: unmodified binary distribution WITHOUT Exhibit C
-- is still a VIOLATION (preventing oversimplified fast-exit estoppel bugs).
theorem fastExit_unmodified_dist_requires_notices (f : GuideFacts)
    (hmod : f.modified = false) (hdist : f.distributing = true)
    (hnotice : f.exhibitCIntact = false) :
    evalFastExit rc3 f = .violation := by
  have hinc : (rc3.inclusion == .optional) = false := by decide
  simp [evalFastExit, hmod, hdist, hnotice, hinc,
    combineStep_violation_left, combineStep_violation_right]

#print axioms fastExit_eq_walk
#print axioms fastExit_unmodified_clear
#print axioms fastExit_private_rd_clear
#print axioms fastExit_unmodified_dist_requires_notices

end Book.FastExit
