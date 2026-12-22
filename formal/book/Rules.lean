import Policy
import Grants
import Distribution
import Remedies
import Notice
import History
import Normative

namespace Book
open RC3 Book.Policy

inductive Control where
  | greater | inclusive
  deriving DecidableEq, Lean.FromJson

inductive ConditionScope where
  | copyright | both
  deriving DecidableEq, Lean.FromJson

inductive ForkBase where
  | exact | optional
  deriving DecidableEq, Lean.FromJson

inductive Election where
  | conflict | unconditional
  deriving DecidableEq, Lean.FromJson

inductive DefaultVersion where
  | received | later
  deriving DecidableEq, Lean.FromJson

inductive Holders where
  | all | any
  deriving DecidableEq, Lean.FromJson

inductive Inclusion where
  | required | optional
  deriving DecidableEq, Lean.FromJson

inductive Agent where
  | guidance | binding
  deriving DecidableEq, Lean.FromJson

-- A misdirected cross-reference is unsupported, never a new source of rights.
inductive SourceRef where
  | distribution
  deriving DecidableEq

inductive RouteRef where
  | upstream
  deriving DecidableEq

structure Rules where
  control : Control
  ownership : Nat
  grant : Boundary
  track : ConditionScope
  source : SourceRef
  charge : Boundary
  notice : Nat
  cure : Nat
  survival : Boundary
  omitted : DefaultVersion
  route : RouteRef
  fork : ForkBase
  interference : Nat
  holders : Holders
  permission : Permission.Policy
  election : Election
  inclusion : Inclusion
  agent : Agent
  normative : Normative.Ir
  deriving DecidableEq

def rc3 : Rules := {
  control := .greater, ownership := 50, grant := .inclusive
  track := .copyright
  source := .distribution, charge := .inclusive, notice := 60, cure := 30
  survival := .strict
  omitted := .received, route := .upstream, interference := 30
  fork := .exact
  holders := .all, permission := Permission.policy
  election := .conflict
  inclusion := .required, agent := .guidance
  normative := Normative.rc3
}

def rc4 : Rules := {
  rc3 with
  control := .inclusive
  normative := {
    rc3.normative with
    termination := { rc3.normative.termination with repeatAndWillfulNeedWriting := false }
  }
}

-- Each slot occupies exactly one place in reading order. The Python renderer
-- sees strings only. All policy parameters regain their types at the boundary.
structure Slot where
  id : String
  value : String
  deriving DecidableEq, Lean.FromJson, Lean.ToJson

private def boundaryName : Boundary → String
  | .inclusive => "inclusive"
  | .strict => "strict"

private def boolTag (b : Bool) (t f : String) : String :=
  if b then t else f

private def parseTag (key raw t f : String) : Except String Bool :=
  if raw == t then .ok true
  else if raw == f then .ok false
  else .error s!"invalid value for {key}"

def encode (p : Rules) : List Slot := [
  ⟨"control", if p.control = .greater then "greater" else "inclusive"⟩,
  ⟨"ownership", toString p.ownership⟩,
  ⟨"grant", boundaryName p.grant⟩,
  ⟨"patent_removed", boolTag p.normative.patent.excludesRemoved "removed" "retained"⟩,
  ⟨"patent_combo", boolTag p.normative.patent.excludesExternalCombo "except" "even"⟩,
  ⟨"patent_absent", boolTag p.normative.patent.excludesIndependent "absent" "present"⟩,
  ⟨"track", if p.track = .copyright then "copyright" else "both"⟩,
  ⟨"source_restrict", boolTag p.normative.delivery.forbidsSourceRestriction "may_not" "may"⟩,
  ⟨"source", match p.source with | .distribution => "3.1"⟩,
  ⟨"charge", boundaryName p.charge⟩,
  ⟨"exec_rights", boolTag p.normative.delivery.preservesSourceRights "prohibit" "may"⟩,
  ⟨"notice_alter", boolTag p.normative.delivery.forbidsSubstantiveNoticeEdit "may_not" "may"⟩,
  ⟨"impossibility_nda", boolTag p.normative.delivery.excludesPrivateNda "is_not" "is"⟩,
  ⟨"notice", toString p.notice⟩,
  ⟨"cure", toString p.cure⟩,
  ⟨"repeat_writing", boolTag p.normative.termination.repeatAndWillfulNeedWriting "unless" "even_if"⟩,
  ⟨"patent_defenses", boolTag p.normative.termination.excludesDefensiveClaims "excluding" "including"⟩,
  ⟨"patent_scope_term", boolTag p.normative.termination.terminatesAllContributors "all" "sued_only"⟩,
  ⟨"survival", boundaryName p.survival⟩,
  ⟨"omitted", if p.omitted = .received then "received" else "later"⟩,
  ⟨"incompat_attach", boolTag p.normative.incompatRequired "must" "may"⟩,
  ⟨"service_material", boolTag p.normative.triggers.serviceNeedsMaterial "material" "touches"⟩,
  ⟨"internal_material", boolTag p.normative.triggers.internalNeedsMaterial "material" "touches"⟩,
  ⟨"funding_material", boolTag p.normative.triggers.fundingNeedsMaterial "material" "touches"⟩,
  ⟨"exclusions_polarity", boolTag p.normative.triggers.exemptionsExcluded "are_not" "are"⟩,
  ⟨"cond_polarity", boolTag p.normative.reciprocity.conditionNecessary "only_if" "if"⟩,
  ⟨"boundary", boundaryName p.permission.deadline.boundary⟩,
  ⟨"choice", if p.permission.deadline.choice = .earliest then "earliest" else "latest"⟩,
  ⟨"route", match p.route with | .upstream => "11.3(c)"⟩,
  ⟨"fork", if p.fork = .exact then "exact" else "optional"⟩,
  ⟨"patch_desc", boolTag p.normative.reciprocity.patchNeedsDescription "required" "optional"⟩,
  ⟨"fallback_guard", boolTag p.normative.reciprocity.fallbackOnlyWhenUnavailable "forbids" "permits"⟩,
  ⟨"withdraw_prohibit", boolTag p.normative.reciprocity.forbidsIntentionalWithdrawal "must_not" "may"⟩,
  ⟨"interference", toString p.interference⟩,
  ⟨"holders", if p.holders = .all then "all" else "any"⟩,
  ⟨"delegated", if p.permission.delegated then "yes" else "no"⟩,
  ⟨"election", if p.election = .conflict then "conflict" else "unconditional"⟩,
  ⟨"inclusion", if p.inclusion = .required then "required" else "optional"⟩,
  ⟨"agent", if p.agent = .guidance then "guidance" else "binding"⟩,
  ⟨"agent_confirm", boolTag p.normative.agent.mustConfirmWithOperator "must" "optional"⟩,
  ⟨"agent_secrets", boolTag p.normative.agent.avoidsPublishingSecrets "avoid" "publish"⟩]

def decode (slots : List Slot) : Except String Rules := do
  let field (key : String) : Except String String :=
    match slots.find? (fun s => s.id == key) with
    | none => .error s!"missing {key}"
    | some s => .ok s.value
  let number (key : String) : Except String Nat := do
    let some n := (← field key).toNat? | throw s!"invalid number in {key}"
    return n
  let flag (key t f : String) : Except String Bool := do
    parseTag key (← field key) t f
  unless (← field "source") == "3.1" && (← field "route") == "11.3(c)" do
    throw "unsupported reference"
  let delegated ← flag "delegated" "yes" "no"
  let norm : Normative.Ir := {
    patent := ⟨
      ← flag "patent_removed" "removed" "retained",
      ← flag "patent_combo" "except" "even",
      ← flag "patent_absent" "absent" "present"⟩
    delivery := ⟨
      ← flag "source_restrict" "may_not" "may",
      ← flag "exec_rights" "prohibit" "may",
      ← flag "notice_alter" "may_not" "may",
      ← flag "impossibility_nda" "is_not" "is"⟩
    termination := ⟨
      ← flag "repeat_writing" "unless" "even_if",
      ← flag "patent_defenses" "excluding" "including",
      ← flag "patent_scope_term" "all" "sued_only"⟩
    triggers := ⟨
      ← flag "service_material" "material" "touches",
      ← flag "internal_material" "material" "touches",
      ← flag "funding_material" "material" "touches",
      ← flag "exclusions_polarity" "are_not" "are"⟩
    reciprocity := ⟨
      ← flag "cond_polarity" "only_if" "if",
      ← flag "patch_desc" "required" "optional",
      ← flag "fallback_guard" "forbids" "permits",
      ← flag "withdraw_prohibit" "must_not" "may"⟩
    incompatRequired := ← flag "incompat_attach" "must" "may"
    agent := ⟨
      ← flag "agent_confirm" "must" "optional",
      ← flag "agent_secrets" "avoid" "publish"⟩
  }
  let recovered : Rules := {
    control := ← Lean.fromJson? (.str (← field "control"))
    ownership := ← number "ownership"
    grant := ← Lean.fromJson? (.str (← field "grant"))
    track := ← Lean.fromJson? (.str (← field "track"))
    source := .distribution
    charge := ← Lean.fromJson? (.str (← field "charge"))
    notice := ← number "notice"
    cure := ← number "cure"
    survival := ← Lean.fromJson? (.str (← field "survival"))
    omitted := ← Lean.fromJson? (.str (← field "omitted"))
    route := .upstream
    fork := ← Lean.fromJson? (.str (← field "fork"))
    interference := ← number "interference"
    holders := ← Lean.fromJson? (.str (← field "holders"))
    permission := ⟨⟨← Lean.fromJson? (.str (← field "choice")),
      ← Lean.fromJson? (.str (← field "boundary"))⟩, delegated⟩
    election := ← Lean.fromJson? (.str (← field "election"))
    inclusion := ← Lean.fromJson? (.str (← field "inclusion"))
    agent := ← Lean.fromJson? (.str (← field "agent"))
    normative := norm
  }
  unless slots == encode recovered do throw "invalid slot order, multiplicity or spelling"
  return recovered

-- §§1.14 and 2.2. Shares are measured in basis points.
def controlTest (p : Rules) (management : Bool) (shares : Nat) :=
  management || match p.control with
  | .greater => decide (shares > p.ownership * 100)
  | .inclusive => decide (shares ≥ p.ownership * 100)

def within (b : Boundary) (a d : Nat) : Bool :=
  match b with | .inclusive => decide (a ≤ d) | .strict => decide (a < d)

def effective (p : Rules) (offered allowed : Bool) (first : Option Nat) (day : Nat) :=
  offered && allowed && first.any (fun date => within p.grant date day)

theorem controlAgreement (m : Bool) (s : Nat) :
    controlTest rc3 m s = controls m s := by rfl

theorem grantAgreement (o l : Bool) (f : Option Nat) (d : Nat) :
    effective rc3 o l f d = grantEffective o l f d := by rfl

-- §2.7. Keep §5.1 indirect termination questions separate.
def conditions (p : Rules) (track : GrantTrack) (dist pub notice : Verdict) :=
  match track with
  | .copyright => combine dist (combine pub notice)
  | .patent => if p.track = ConditionScope.both then combine dist (combine pub notice) else dist

theorem trackAgreement (t : GrantTrack) (d p i : Verdict) :
    conditions rc3 t d p i = grantConditions t d p i := by cases t <;> rfl

-- §§3.2(a) and 5.1. First non-willful violation only.
def delivery (p : Rules) (e : ExecutableTerms) : Verdict :=
  if e.available && e.informed && e.reasonable && e.timely &&
      within p.charge e.price e.cost && e.preservesSourceRights then
    match p.source with | .distribution => sourceTerms e.source
  else .violation

def cureTest (p : Rules) (asOf restored : Nat) (receipt : Option Nat) : RightsStatus :=
  if asOf < restored then .terminated else
  match receipt.filter (· ≤ asOf) with
  | some n => if restored ≤ n + p.cure then .ongoing else .review
  | none => if restored + p.notice < asOf then .ongoing else .provisional

theorem deliveryAgreement (e : ExecutableTerms) :
    delivery rc3 e = executableTerms e := by rfl

theorem cureAgreement (d r : Nat) (n : Option Nat) :
    cureTest rc3 d r n = firstCure d r n := by rfl

-- §5.3. Compare instants even if both events fall on the same local day.
def survivalTest (p : Rules) (who : Recipient) (valid : Bool) (grant terminated : Nat) :=
  who == .endUser && valid && within p.survival grant terminated

theorem survivalAgreement (who : Recipient) (v : Bool) (g t : Nat) :
    survivalTest rc3 who v g t = survives who v g t := by rfl

-- §10.2. The obligation to state the version remains separate.
def allowed (p : Rules) (line : VersionLine) (choice : VersionChoice) :=
  choice == .received || ((line == .orLater ||
    (line == .omitted && p.omitted == .later)) && choice == .subsequentCanonical)

theorem versionAgreement (l : VersionLine) (c : VersionChoice) :
    allowed rc3 l c = versionAllowed l c := by cases l <;> cases c <;> rfl

-- §§11.3(a,c,e,g). Keep permission reasons separate from ordinary clearance.
def forRoute (policy : ForkBase) (d : Disclosure) : Disclosure :=
  match policy with
  | .exact => d
  | .optional => if d.route == .fork then {d with exactBase := true} else d

theorem forkAgreement (d : Disclosure) (usable : Bool) (h : d.route = .fork) :
    qualifies usable (forRoute rc3.fork d) =
      (d.publicAccess && d.complete && (d.official && d.exactBase)) := by
  simp only [rc3, forRoute, qualifies, h]

def initial (p : Rules) (r : Release) :=
  let reports := match p.fork with
    | .exact => r.reports
    | .optional => r.reports.map (forRoute .optional)
  match p.route with | .upstream => evaluate p.permission.deadline {r with reports}

def availability (p : Rules) (today : Nat) : Availability → Verdict
  | .preserved => .clear
  | .withdrawn => .violation
  | .interference none _ => .review
  | .interference (some known) restored =>
    let last := restored.getD today
    if known > today || last < known || last > today then .review
    else if last ≤ known + p.interference then .clear else .violation

def decision (p : Rules) (actor : Nat) (act : Permission.Act) (r : Release)
    (c : Permission.Claim) (steward : Bool) : Permission.Decision :=
  let evidence := Permission.evidenceFor ⟨actor, r.version, act⟩ c steward
  let effectiveEvidence := match p.holders, evidence with
    | .any, .partialSignatures => Permission.Evidence.holders
    | _, e => e
  Permission.resolve p.permission (initial p r) effectiveEvidence

theorem initialAgreement (r : Release) : initial rc3 r = assess r := agrees r

theorem availabilityAgreement (d : Nat) (a : Availability) :
    availability rc3 d a = continuity d a := by
  cases a with
  | interference aware _ => cases aware <;> rfl
  | _ => rfl

theorem permissionAgreement (n : Nat) (act : Permission.Act) (r : Release)
    (c : Permission.Claim) (s : Bool) :
    (decision rc3 n act r c s).verdict = underAuthority
      (Permission.authority (Permission.evidenceFor ⟨n, r.version, act⟩ c s)) r := by
  exact Permission.agreement n act r c s

-- §11.6. Displacement concerns only this recipient and this copy.
def electionTest (p : Rules) (eligible exhibitB elected conflicts : Bool) :=
  eligible && !exhibitB && elected &&
    (match p.election with | .conflict => conflicts | .unconditional => true)

theorem electionAgreement (q b e c : Bool) :
    electionTest rc3 q b e c = displaced q b e c := by rfl

-- §§11.7(a,b). The holder is the initial Contributor in this model.
def duty (p : Rules) (role : Role) (kind : Delivery) (intact : Bool) : Verdict :=
  if role == .agent && p.agent == .guidance then .clear
  else if kind == .adoption && p.inclusion == .optional then .clear
  else if kind == .other || intact then .clear else .violation

theorem dutyAgreement (role : Role) (kind : Delivery) (intact : Bool) :
    duty rc3 role kind intact = noticeDuty role kind intact := by
  cases role <;> cases kind <;> cases intact <;> rfl

-- Only structural equality supplies the witness used by the export checker.
def acceptFor (target : Rules) (slots : List Slot) : Except String {p : Rules // p = target} := do
  let p ← decode slots
  if h : p = target then return ⟨p, h⟩
  else throw "recovered rule mismatch"

def accept (slots : List Slot) : Except String {p : Rules // p = rc3} :=
  acceptFor rc3 slots

-- Json.parse drops duplicate keys. Comparing re-encoded bytes additionally
-- rejects duplicates, omitted fields, and noncanonical object spellings.
def checkValidInput (raw : String) : Except String Rules := do
  let json ← Lean.Json.parse raw
  let slots : List Slot ← Lean.fromJson? json
  unless (Lean.toJson slots).compress == raw do throw "noncanonical rule encoding"
  decode slots

def checkInputFor (target : Rules) (raw : String) : Except String {p : Rules // p = target} := do
  let json ← Lean.Json.parse raw
  let slots : List Slot ← Lean.fromJson? json
  unless (Lean.toJson slots).compress == raw do throw "noncanonical rule encoding"
  acceptFor target slots

def checkInput (raw : String) : Except String {p : Rules // p = rc3} :=
  checkInputFor rc3 raw

def checkInputRC4 (raw : String) : Except String {p : Rules // p = rc4} :=
  checkInputFor rc4 raw

-- RC4 policy improvement proofs (#30, #31).
theorem rc4Closes5050JV :
    controlTest rc4 false 5000 = true ∧ controlTest rc3 false 5000 = false := by decide

theorem rc4RepeatSilenceRestores :
    Normative.evalCureStatus rc4.normative.termination 111
      ⟨10, .repeatAfterNotice, some 50, some 20, none⟩ = .ongoing := by decide

private def wire (slots : List Slot) := (Lean.toJson slots).compress
private def valid (raw : String) := (checkInput raw).toOption.isSome

#guard valid (wire (encode rc3))
#guard !valid (wire (encode rc3).reverse)
#guard !valid (wire (encode rc3).tail)
#guard !valid (wire (encode rc3 ++ [⟨"agent_secrets", "avoid"⟩]))
#guard !valid ((wire (encode rc3)).replace "\"50\"" "\"050\"")
#guard !valid ((wire (encode rc3)).replace "\"id\":" "\"id\":\"fake\",\"id\":")
#guard !valid ((wire (encode rc3)).replace "\"id\":" "\"extra\":0,\"id\":")
#guard !valid ((wire (encode rc3)).dropEnd 1).toString
#guard !valid (wire (encode rc3) ++ "\n{}")

-- Distinguishing inputs for each editable parameter. The two reference
-- targets have no alternative meaning in this edition and fail in decode.
example : controlTest rc3 false 5000 ≠
    controlTest {rc3 with control := .inclusive} false 5000 := by decide
example : controlTest rc3 false 5001 ≠
    controlTest {rc3 with ownership := 51} false 5001 := by decide
example : effective rc3 true true (some 7) 7 ≠
    effective {rc3 with grant := .strict} true true (some 7) 7 := by decide
private def atCost : ExecutableTerms :=
  ⟨⟨true, true, true, true, true⟩, true, true, true, true, 10, 10, true⟩
example : delivery rc3 atCost ≠ delivery {rc3 with charge := .strict} atCost := by decide
example : cureTest rc3 62 1 none ≠ cureTest {rc3 with notice := 61} 62 1 none := by decide
example : cureTest rc3 32 32 (some 1) ≠
    cureTest {rc3 with cure := 31} 32 32 (some 1) := by decide
example : allowed rc3 .omitted .subsequentCanonical ≠
    allowed {rc3 with omitted := .later} .omitted .subsequentCanonical := by decide

private def sold : Release := commercial 7 1 []
example : conditions rc3 .patent .clear .violation .clear ≠
    conditions {rc3 with track := .both} .patent .clear .violation .clear := by decide
example : survivalTest rc3 .endUser true 8 8 ≠
    survivalTest {rc3 with survival := .inclusive} .endUser true 8 8 := by decide
private def unbased : Release :=
  {sold with reports := [⟨7, 1, .fork, true, true, true, false, false⟩]}
example : initial rc3 unbased ≠ initial {rc3 with fork := .optional} unbased := by decide
example : electionTest rc3 true false true false ≠
    electionTest {rc3 with election := .unconditional} true false true false := by decide
private def posted (day : Nat) : Release :=
  {sold with reports := [⟨7, day, .fork, true, true, true, true, false⟩]}
private def twoSales : Release :=
  {(posted 2) with events := sold.events ++ [⟨7, 3, .sale, none, false⟩]}
example : initial rc3 (posted 1) ≠
    initial {rc3 with permission := ⟨⟨.earliest, .strict⟩, true⟩} (posted 1) := by decide
example : initial rc3 twoSales ≠
    initial {rc3 with permission := ⟨⟨.latest, .inclusive⟩, true⟩} twoSales := by decide
example : availability rc3 32 (.interference (some 1) none) ≠
    availability {rc3 with interference := 31} 32 (.interference (some 1) none) := by decide
private def saleDecision (p : Rules) (e : Permission.Evidence) :=
  decision p 1 .distribute sold ⟨⟨1, 7, .distribute⟩, e⟩ false
example : saleDecision rc3 .partialSignatures ≠
    saleDecision {rc3 with holders := .any} .partialSignatures := by decide
example : saleDecision rc3 .delegate ≠
    saleDecision {rc3 with permission := ⟨base, false⟩} .delegate := by decide
example : duty rc3 .holder .adoption false ≠
    duty {rc3 with inclusion := .optional} .holder .adoption false := by decide
example : duty rc3 .agent .source false ≠
    duty {rc3 with agent := .binding} .agent .source false := by decide

#print axioms controlAgreement
#print axioms grantAgreement
#print axioms trackAgreement
#print axioms deliveryAgreement
#print axioms cureAgreement
#print axioms survivalAgreement
#print axioms versionAgreement
#print axioms initialAgreement
#print axioms forkAgreement
#print axioms availabilityAgreement
#print axioms permissionAgreement
#print axioms electionAgreement
#print axioms dutyAgreement
#print axioms rc4Closes5050JV
#print axioms rc4RepeatSilenceRestores

end Book
