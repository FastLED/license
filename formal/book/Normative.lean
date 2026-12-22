import Grants
import Distribution
import Remedies
import Notice
import Reciprocity

-- Typed normative IR for operative license rules across §§2–5, §§10–11, and Exhibit C.
-- Each structure represents first-class deontic/normative constraints in Lean that both:
--   (1) evaluate to executable Lean semantics proven equivalent to RC3.*, and
--   (2) export canonical slots realized as idiomatic legal English.
namespace Book.Normative
open RC3

inductive Deontic where
  | must | mustNot | may | mayNot
  deriving DecidableEq, Lean.FromJson

inductive Polarity where
  | required | optional
  deriving DecidableEq, Lean.FromJson

inductive ScopePolarity where
  | excluded | included
  deriving DecidableEq, Lean.FromJson

structure PatentNorm where
  excludesRemoved : Bool
  excludesExternalCombo : Bool
  excludesIndependent : Bool
  deriving DecidableEq

structure DeliveryNorm where
  forbidsSourceRestriction : Bool
  preservesSourceRights : Bool
  forbidsSubstantiveNoticeEdit : Bool
  excludesPrivateNda : Bool
  deriving DecidableEq

structure TerminationNorm where
  repeatAndWillfulNeedWriting : Bool
  excludesDefensiveClaims : Bool
  terminatesAllContributors : Bool
  deriving DecidableEq

structure TriggerNorm where
  serviceNeedsMaterial : Bool
  internalNeedsMaterial : Bool
  fundingNeedsMaterial : Bool
  exemptionsExcluded : Bool
  deriving DecidableEq

structure ReciprocityNorm where
  conditionNecessary : Bool
  patchNeedsDescription : Bool
  fallbackOnlyWhenUnavailable : Bool
  forbidsIntentionalWithdrawal : Bool
  deriving DecidableEq

structure AgentNorm where
  mustConfirmWithOperator : Bool
  avoidsPublishingSecrets : Bool
  deriving DecidableEq

structure Ir where
  patent : PatentNorm
  delivery : DeliveryNorm
  termination : TerminationNorm
  triggers : TriggerNorm
  reciprocity : ReciprocityNorm
  incompatRequired : Bool
  agent : AgentNorm
  deriving DecidableEq

def rc3 : Ir := {
  patent := ⟨true, true, true⟩
  delivery := ⟨true, true, true, true⟩
  termination := ⟨true, true, true⟩
  triggers := ⟨true, true, true, true⟩
  reciprocity := ⟨true, true, true, true⟩
  incompatRequired := true
  agent := ⟨true, true⟩
}

-- §2.3(a–c). Patent grant exclusions.
def evalPatentScope (n : PatentNorm) (p : PatentFacts) : Bool :=
  let removedBlock := if n.excludesRemoved then p.removedCode else !p.removedCode
  let comboBlock := if n.excludesExternalCombo then p.combinationOutsideVersion else false
  let indepBlock := if n.excludesIndependent then p.infringedWithoutContribution else !p.infringedWithoutContribution
  p.claim && !(removedBlock || p.thirdPartyModification || comboBlock || indepBlock)

theorem patentScopeAgreement (p : PatentFacts) :
    evalPatentScope rc3.patent p = patentScope p := by rfl

-- §3.1. Source distribution terms.
def evalSourceTerms (n : DeliveryNorm) (s : SourceTerms) : Verdict :=
  let unrestrictedOk := if n.forbidsSourceRestriction then s.unrestricted else true
  if s.underLicense && s.recipientsInformed && s.copyInstructions &&
      unrestrictedOk && s.fullLicense then .clear else .violation

theorem sourceTermsAgreement (s : SourceTerms) :
    evalSourceTerms rc3.delivery s = sourceTerms s := by rfl

-- §3.2(b). Executable form preservation of source rights.
def evalExecRights (n : DeliveryNorm) (e : ExecutableTerms) : Verdict :=
  let rightsOk := if n.preservesSourceRights then e.preservesSourceRights else true
  if e.available && e.informed && e.reasonable && e.timely &&
      e.price ≤ e.cost && rightsOk then evalSourceTerms n e.source else .violation

theorem execRightsAgreement (e : ExecutableTerms) :
    evalExecRights rc3.delivery e = executableTerms e := by rfl

-- §3.4. Notice preservation.
def evalNoticeChange (n : DeliveryNorm) (edit : NoticeEdit) (included : Bool) : Verdict :=
  match edit with
  | .unchanged | .necessaryCorrection => .clear
  | .pointerOnly => if included then .clear else .violation
  | .substantive => if n.forbidsSubstantiveNoticeEdit then .violation else .clear

theorem noticeChangeAgreement (edit : NoticeEdit) (inc : Bool) :
    evalNoticeChange rc3.delivery edit inc = noticeChange edit inc := by
  cases edit <;> rfl

-- §4(b). Statutory impossibility vs private NDA.
def evalImpossibility (n : DeliveryNorm) (cause : Barrier) (ordinary : Verdict)
    (maxComp desc intel prohib : Bool) : Verdict :=
  match cause with
  | .privateContract =>
    if n.excludesPrivateNda then ordinary
    else if maxComp && desc && (intel || prohib) then .clear else .violation
  | .uncertain => .review
  | .bindingLaw => if maxComp && desc && (intel || prohib) then .clear else .violation

theorem impossibilityAgreement (c : Barrier) (o : Verdict) (m d i p : Bool) :
    evalImpossibility rc3.delivery c o m d i p = impossibility c o m d i p := by
  cases c <;> rfl

-- §5.1(b). Repeat / willful termination requires express writing.
def evalCureStatus (n : TerminationNorm) (asOf : Nat) (i : Incident) : RightsStatus :=
  if asOf < i.breach then .unaffected
  else if [i.compliant, i.notice, i.writing].any (fun d => d.any (· < i.breach)) then .review
  else if (i.writing.filter (· ≤ asOf)).isSome then .ongoing
  else match i.kind, i.compliant with
    | .willful, some c =>
      if n.repeatAndWillfulNeedWriting then .terminated
      else if asOf < c then .terminated else .ongoing
    | .repeatAfterNotice, some c =>
      if n.repeatAndWillfulNeedWriting then .terminated
      else if asOf < c then .terminated else .ongoing
    | .willful, none | .repeatAfterNotice, none | _, none => .terminated
    | .repeatWithoutNotice, some c => if asOf < c then .terminated else .review
    | .firstNonwillful, some c => firstCure asOf c i.notice

theorem cureStatusAgreement (asOf : Nat) (i : Incident) :
    evalCureStatus rc3.termination asOf i = cureStatus asOf i := by
  rcases i with ⟨_, k, c, _, _⟩
  cases k <;> cases c <;> rfl

-- §5.2. Patent litigation defensive carve-out and all-Contributors scope.
def evalPatentTermination (n : TerminationNorm) (action : PatentAction) (alleges : Bool) : Bool :=
  let triggers := if n.excludesDefensiveClaims then action == .initialClaim else true
  triggers && alleges

theorem patentTerminationAgreement (a : PatentAction) (al : Bool) :
    evalPatentTermination rc3.termination a al = patentTermination a al := by rfl

def evalContributorStatus (n : TerminationNorm) (action : PatentAction) (alleges : Bool)
    (isSued : Bool) (asOf : Nat) (i : Incident) : RightsStatus :=
  let affected := if n.terminatesAllContributors then true else isSued
  if evalPatentTermination n action alleges && affected then .terminated
  else evalCureStatus n asOf i

theorem contributorStatusAgreement (a : PatentAction) (al sued : Bool) (d : Nat) (i : Incident) :
    evalContributorStatus rc3.termination a al sued d i = contributorStatus a al d i := by
  unfold evalContributorStatus contributorStatus
  rw [patentTerminationAgreement, cureStatusAgreement]
  simp [rc3]

-- §10.4. Incompatible With Secondary Licenses Exhibit B attachment.
def evalIncompatNotice (req : Bool) (initialB attached : Bool) : Verdict :=
  if req && initialB && !attached then .violation else .clear

theorem incompatNoticeAgreement (b a : Bool) :
    evalIncompatNotice rc3.incompatRequired b a = incompatibilityNotice b a := by rfl

-- §11.1(b–d) & exclusions (i–iii). Monetization triggers and exemptions.
def evalTrigger (n : TriggerNorm) (e : Event) : Option Bool :=
  match e.activity with
  | .sale => some true
  | .exempt => some (!n.exemptionsExcluded)
  | .service => if n.serviceNeedsMaterial then e.material else some true
  | .internalUse => if n.internalNeedsMaterial then e.material else some true
  | .tiedFunding => if n.fundingNeedsMaterial then e.material else some true

theorem triggerAgreement (e : Event) :
    evalTrigger rc3.triggers e = trigger e := by
  cases e.activity <;> rfl

-- §11.3(a,c,d). Condition necessity, patch description, fallback guard, withdrawal prohibition.
def evalQualifies (n : ReciprocityNorm) (usable : Bool) (r : Disclosure) : Bool :=
  r.publicAccess && r.complete &&
  match r.route with
  | .pullRequest => r.official
  | .fork => r.official && r.exactBase
  | .patch => r.official && r.exactBase && (if n.patchNeedsDescription then r.described else true)
  | .alternate => if n.fallbackOnlyWhenUnavailable then !usable else true

theorem qualifiesAgreement (u : Bool) (r : Disclosure) :
    evalQualifies rc3.reciprocity u r = qualifies u r := by
  cases r.route <;> rfl

def evalConditionNecessity (n : ReciprocityNorm) (r : Release) : Verdict :=
  if n.conditionNecessary then assess r else .clear

theorem conditionNecessityAgreement (r : Release) :
    evalConditionNecessity rc3.reciprocity r = assess r := by rfl

def evalWithdrawal (n : ReciprocityNorm) (today : Nat) : Availability → Verdict
  | .preserved => .clear
  | .withdrawn => if n.forbidsIntentionalWithdrawal then .violation else .clear
  | .interference aware restored => continuity today (.interference aware restored)

theorem withdrawalAgreement (today : Nat) (a : Availability) :
    evalWithdrawal rc3.reciprocity today a = continuity today a := by
  cases a <;> rfl

-- Exhibit C. Agent operator confirmation and confidentiality withholding.
def evalAdvise (n : AgentNorm) (confirmed : Option Bool) (confidential ready : Bool) : Advice :=
  let authBlock := n.mustConfirmWithOperator && confirmed != some true
  let secretBlock := n.avoidsPublishingSecrets && confidential
  if authBlock || secretBlock then .escalate
  else if ready then .eligible else .prepare

theorem adviseAgreement (auth : Option Bool) (secret ready : Bool) :
    evalAdvise rc3.agent auth secret ready = advise auth secret ready := by
  simp [evalAdvise, advise, rc3]

-- Distinguishing witnesses proving every single new normative slot has observable Lean effect.
private def basePatent : PatentFacts := ⟨true, false, false, false, false⟩
example : evalPatentScope rc3.patent {basePatent with removedCode := true} ≠
    evalPatentScope {rc3.patent with excludesRemoved := false} {basePatent with removedCode := true} := by decide
example : evalPatentScope rc3.patent {basePatent with combinationOutsideVersion := true} ≠
    evalPatentScope {rc3.patent with excludesExternalCombo := false} {basePatent with combinationOutsideVersion := true} := by decide
example : evalPatentScope rc3.patent {basePatent with infringedWithoutContribution := true} ≠
    evalPatentScope {rc3.patent with excludesIndependent := false} {basePatent with infringedWithoutContribution := true} := by decide

private def intactSrc : SourceTerms := ⟨true, true, true, true, true⟩
private def restrictedSrc : SourceTerms := {intactSrc with unrestricted := false}
example : evalSourceTerms rc3.delivery restrictedSrc ≠
    evalSourceTerms {rc3.delivery with forbidsSourceRestriction := false} restrictedSrc := by decide
private def badExec : ExecutableTerms := ⟨intactSrc, true, true, true, true, 0, 0, false⟩
example : evalExecRights rc3.delivery badExec ≠
    evalExecRights {rc3.delivery with preservesSourceRights := false} badExec := by decide
example : evalNoticeChange rc3.delivery .substantive true ≠
    evalNoticeChange {rc3.delivery with forbidsSubstantiveNoticeEdit := false} .substantive true := by decide
example : evalImpossibility rc3.delivery .privateContract .violation true true true false ≠
    evalImpossibility {rc3.delivery with excludesPrivateNda := false} .privateContract .violation true true true false := by decide

private def willfulCase : Incident := ⟨10, .willful, some 20, none, none⟩
example : evalCureStatus rc3.termination 25 willfulCase ≠
    evalCureStatus {rc3.termination with repeatAndWillfulNeedWriting := false} 25 willfulCase := by decide
example : evalPatentTermination rc3.termination .declaratory true ≠
    evalPatentTermination {rc3.termination with excludesDefensiveClaims := false} .declaratory true := by decide
example : evalContributorStatus rc3.termination .initialClaim true false 25 ⟨10, .firstNonwillful, some 20, none, none⟩ ≠
    evalContributorStatus {rc3.termination with terminatesAllContributors := false} .initialClaim true false 25 ⟨10, .firstNonwillful, some 20, none, none⟩ := by decide
example : evalIncompatNotice rc3.incompatRequired true false ≠
    evalIncompatNotice false true false := by decide

example : evalTrigger rc3.triggers ⟨1, 1, .service, some false, false⟩ ≠
    evalTrigger {rc3.triggers with serviceNeedsMaterial := false} ⟨1, 1, .service, some false, false⟩ := by decide
example : evalTrigger rc3.triggers ⟨1, 1, .internalUse, some false, false⟩ ≠
    evalTrigger {rc3.triggers with internalNeedsMaterial := false} ⟨1, 1, .internalUse, some false, false⟩ := by decide
example : evalTrigger rc3.triggers ⟨1, 1, .tiedFunding, some false, false⟩ ≠
    evalTrigger {rc3.triggers with fundingNeedsMaterial := false} ⟨1, 1, .tiedFunding, some false, false⟩ := by decide
example : evalTrigger rc3.triggers ⟨1, 1, .exempt, none, false⟩ ≠
    evalTrigger {rc3.triggers with exemptionsExcluded := false} ⟨1, 1, .exempt, none, false⟩ := by decide

example : evalConditionNecessity rc3.reciprocity (commercial 7 1 []) ≠
    evalConditionNecessity {rc3.reciprocity with conditionNecessary := false} (commercial 7 1 []) := by decide
example : evalQualifies rc3.reciprocity true ⟨7, 1, .patch, true, true, true, true, false⟩ ≠
    evalQualifies {rc3.reciprocity with patchNeedsDescription := false} true ⟨7, 1, .patch, true, true, true, true, false⟩ := by decide
example : evalQualifies rc3.reciprocity true ⟨7, 1, .alternate, true, true, false, false, false⟩ ≠
    evalQualifies {rc3.reciprocity with fallbackOnlyWhenUnavailable := false} true ⟨7, 1, .alternate, true, true, false, false, false⟩ := by decide
example : evalWithdrawal rc3.reciprocity 10 .withdrawn ≠
    evalWithdrawal {rc3.reciprocity with forbidsIntentionalWithdrawal := false} 10 .withdrawn := by decide

example : evalAdvise rc3.agent none false true ≠
    evalAdvise {rc3.agent with mustConfirmWithOperator := false} none false true := by decide
example : evalAdvise rc3.agent (some true) true true ≠
    evalAdvise {rc3.agent with avoidsPublishingSecrets := false} (some true) true true := by decide

#print axioms patentScopeAgreement
#print axioms sourceTermsAgreement
#print axioms execRightsAgreement
#print axioms noticeChangeAgreement
#print axioms impossibilityAgreement
#print axioms cureStatusAgreement
#print axioms patentTerminationAgreement
#print axioms contributorStatusAgreement
#print axioms incompatNoticeAgreement
#print axioms triggerAgreement
#print axioms qualifiesAgreement
#print axioms conditionNecessityAgreement
#print axioms withdrawalAgreement
#print axioms adviseAgreement

end Book.Normative
