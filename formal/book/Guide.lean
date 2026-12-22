import Rules
import Scenarios

-- Lean 4 model of the 12-step user decision guide (formal/book/guide.py),
-- proving that walking the decision paths for canonical scenarios A–H agrees
-- with the maintained RC3 Lean predicates.
namespace Book.Guide
open RC3

inductive StepOutcome where
  | clear | violation | review
  deriving Repr, DecidableEq

def combineStep : StepOutcome → StepOutcome → StepOutcome
  | .violation, _ | _, .violation => .violation
  | .review, _ | _, .review => .review
  | .clear, .clear => .clear

structure GuideFacts where
  modified : Bool
  controlled : Bool
  monetized : Bool
  writtenPermission : Option Bool  -- some true = all/delegated; some false = none; none = uncertain
  routeUsable : Bool
  timelyPublic : Bool
  stayedPublic : Bool
  outsideLossWithinWindow : Bool
  distributing : Bool
  buyerSourceOk : Bool
  secondaryDisplaced : Bool
  exhibitCIntact : Bool
  agentSecretOrUnauth : Bool
  curedInTime : Option Bool  -- none = no breach; some true = timely cure; some false = late/review

-- Walk the 12 decision steps parameterized by Lean Rules.
def walk (p : Rules) (f : GuideFacts) : StepOutcome :=
  let publicResult : StepOutcome :=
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
  let deliveryResult : StepOutcome :=
    if !f.distributing then .clear
    else if f.buyerSourceOk then .clear else .violation
  let noticeResult : StepOutcome :=
    if !f.distributing then .clear
    else if f.exhibitCIntact || p.inclusion == .optional then .clear
    else .violation
  let agentResult : StepOutcome :=
    if f.agentSecretOrUnauth then .review else .clear
  let cureResult : StepOutcome :=
    match f.curedInTime with
    | none => .clear
    | some true => .clear
    | some false => .review
  combineStep publicResult
    (combineStep deliveryResult (combineStep noticeResult (combineStep agentResult cureResult)))

private def toStep : Verdict → StepOutcome
  | .clear => .clear
  | .violation => .violation
  | .review => .review

-- Canonical scenario A–H guide inputs.
private def base : GuideFacts :=
  ⟨true, true, true, some false, true, true, true, false, true, true, false, true, false, none⟩

def caseA : GuideFacts := {base with timelyPublic := false}
def caseB : GuideFacts := base
def caseC : GuideFacts := {base with stayedPublic := false}
def caseD_timely : GuideFacts := {base with stayedPublic := false, outsideLossWithinWindow := true}
def caseD_late : GuideFacts := {base with stayedPublic := false, outsideLossWithinWindow := false}
def caseE_exempt : GuideFacts := {caseA with writtenPermission := some true}
def caseE_review : GuideFacts := {caseA with writtenPermission := none}
def caseF_elected : GuideFacts := {caseA with secondaryDisplaced := true}
def caseF_blocked : GuideFacts := caseA
def caseG_late : GuideFacts := {base with curedInTime := some false}
def caseH_missingC : GuideFacts := {base with exhibitCIntact := false, agentSecretOrUnauth := true}

-- Agreement theorems comparing walk rc3 against the maintained RC3 model on A–H.
private def sale : Event := ⟨7, 20, .sale, none, false⟩
private def fork : Disclosure := ⟨7, 20, .fork, true, true, true, true, false⟩
private def sold : Release := commercial 7 20 []
private def posted : Release := commercial 7 20 [fork]
private def okDelivery : ExecutableTerms :=
  ⟨⟨true, true, true, true, true⟩, true, true, true, true, 0, 0, true⟩

theorem guideAgreesCaseA :
    walk rc3 caseA =
      toStep (grantConditions .copyright (executableTerms okDelivery) (assess sold) .clear) := by
  decide

theorem guideAgreesCaseB :
    walk rc3 caseB =
      toStep (grantConditions .copyright (executableTerms okDelivery) (assess posted) .clear) := by
  decide

theorem guideAgreesCaseC :
    walk rc3 caseC = toStep (continuity 60 .withdrawn) := by
  decide

theorem guideAgreesCaseD_timely :
    walk rc3 caseD_timely = toStep (continuity 60 (.interference (some 22) (some 52))) := by
  decide

theorem guideAgreesCaseD_late :
    walk rc3 caseD_late = toStep (continuity 60 (.interference (some 22) (some 53))) := by
  decide

theorem guideAgreesCaseE_exempt :
    walk rc3 caseE_exempt = toStep (underAuthority .writtenByAll sold) := by
  decide

theorem guideAgreesCaseE_review :
    walk rc3 caseE_review = toStep (underAuthority .unresolved sold) := by
  decide

theorem guideAgreesCaseF_elected :
    walk rc3 caseF_elected =
      toStep (underAuthority (.recipientDistribution true false true true) sold) := by
  decide

theorem guideAgreesCaseF_blocked :
    walk rc3 caseF_blocked =
      toStep (underAuthority (.recipientDistribution true true true true) sold) := by
  decide

theorem guideAgreesCaseG_late :
    walk rc3 caseG_late = .review ∧
      cureStatus 52 ⟨20, .firstNonwillful, some 52, some 21, none⟩ = .review := by
  decide

theorem guideAgreesCaseH :
    walk rc3 caseH_missingC =
      toStep (grantConditions .copyright (executableTerms okDelivery) (assess posted)
        (noticeDuty .operator .sourceLocation false)) := by
  decide

-- Unchanged code skips public return but still enforces buyer delivery.
theorem guideUnchangedDelivery :
    walk rc3 {base with modified := false, timelyPublic := false, buyerSourceOk := false} =
      .violation := by
  decide

-- Flipping withdraw_prohibit in Lean rules updates the guide outcome automatically.
theorem guideReflectsRuleChange :
    walk {rc3 with normative := {rc3.normative with
        reciprocity := {rc3.normative.reciprocity with forbidsIntentionalWithdrawal := false}}}
      caseC = .clear := by
  decide

#print axioms guideAgreesCaseA
#print axioms guideAgreesCaseB
#print axioms guideAgreesCaseC
#print axioms guideAgreesCaseD_timely
#print axioms guideAgreesCaseD_late
#print axioms guideAgreesCaseE_exempt
#print axioms guideAgreesCaseE_review
#print axioms guideAgreesCaseF_elected
#print axioms guideAgreesCaseF_blocked
#print axioms guideAgreesCaseG_late
#print axioms guideAgreesCaseH
#print axioms guideUnchangedDelivery
#print axioms guideReflectsRuleChange

end Book.Guide
