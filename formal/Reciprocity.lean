import Domain

namespace RC3

-- §11.1. An event is attributable to the operator (including a commissioned
-- change). A reseller without control has no such event. Retirement does not
-- undo a tool's material contribution to a later monetized product.
def trigger (e : Event) : Option Bool :=
  match e.activity with
  | .sale => some true
  | .exempt => some false
  | .service | .internalUse | .tiedFunding => e.material

theorem retiredTool (v d : Nat) :
    trigger ⟨v, d, .internalUse, some true, true⟩ = some true := by rfl

-- §11.3(a) First applicable event, never the most recent one. Count
-- uncertain events only on the conservative pass.
def firstDay (v : Nat) (unknown : Bool) : List Event → Option Nat
  | [] => none
  | e :: rest =>
    let later := firstDay v unknown rest
    if e.version == v && (trigger e).getD unknown then
      some (min e.day (later.getD e.day))
    else later

-- §11.3(b,c). Complete means reconstructable Compliance Source including
-- required build information. A PR delta is complete only with its exact base.
def qualifies (usable : Bool) (r : Disclosure) : Bool :=
  r.publicAccess && r.complete &&
  match r.route with
  | .pullRequest => r.official
  | .fork => r.official && r.exactBase
  | .patch => r.official && r.exactBase && r.described
  | .alternate => !usable

def timely (v due : Nat) (usable : Bool) (r : Disclosure) : Bool :=
  r.version == v && qualifies usable r && decide (r.day ≤ due)

private def checkDeadline (r : Release) (due : Option Nat) : Verdict :=
  match due with
  | none => .clear
  | some day =>
    if r.reports.any (timely r.version day r.upstreamUsable) then .clear else .violation

def atDeadline (r : Release) (unknown : Bool) : Verdict :=
  checkDeadline r (firstDay r.version unknown r.events)

-- Only §11.3(a-c) for a version under RC3, before applying exceptions.
-- There is no presumption of satisfaction of §§3 or 11.7.
def assessOn (r : Release) (due possible : Option Nat) : Verdict :=
  match r.work with
  | .unchanged | .independent => .clear
  | .ambiguous => .review
  | .modified =>
    if checkDeadline r due = .violation then .violation
    else if checkDeadline r possible = .violation then .review else .clear

def assess (r : Release) : Verdict :=
  assessOn r (firstDay r.version false r.events) (firstDay r.version true r.events)

-- §11.3(g) is act-specific. §11.6 affects only the eligible recipient's
-- distribution of that copy. It does not erase an earlier operator breach.
inductive Authority where
  | standard
  | writtenByAll
  | recipientDistribution (qualifyingCombination exhibitB elected conflicts : Bool)
  | recipientService (eligible exhibitB elected conflicts : Bool)
  | unresolved
  deriving Repr, Lean.FromJson

def displaced (eligible exhibitB elected conflicts : Bool) : Bool :=
  eligible && !exhibitB && elected && conflicts

def applyAuthority (a : Authority) (ordinary : Verdict) : Verdict :=
  match a with
  | .standard => ordinary
  | .writtenByAll => .clear
  | .unresolved => .review
  | .recipientDistribution eligible exhibitB elected conflicts =>
    if displaced eligible exhibitB elected conflicts then .clear else ordinary
  | .recipientService eligible exhibitB elected conflicts =>
    if displaced eligible exhibitB elected conflicts && ordinary != .clear then .review
    else ordinary

def underAuthority (a : Authority) (r : Release) : Verdict :=
  applyAuthority a (assess r)

-- §§11.3(d,e). Evaluate a loss of previously compliant disclosure.
-- A full surviving copy includes all unmerged material. The window is
-- measured from awareness, not the first sale. This cannot cure a late sale.
inductive Availability where
  | preserved
  | withdrawn
  | interference (aware restored : Option Nat)
  deriving Repr

def continuity (today : Nat) : Availability → Verdict
  | .preserved => .clear
  | .withdrawn => .violation
  | .interference none _ => .review
  | .interference (some known) restored =>
    let untilDay := restored.getD today
    if known > today || untilDay < known || untilDay > today then .review
    else if untilDay ≤ known + 30 then .clear else .violation

-- Evaluate both possible trigger histories. A possible earlier duty
-- cannot be ignored when an otherwise adequate report is withdrawn.
def publication (a : Authority) (r : Release) (today : Nat) (state : Availability) : Verdict :=
  if r.events.any (·.day > today) || r.reports.any (·.day > today) then .review else
  let due := firstDay r.version false r.events
  let possible := firstDay r.version true r.events
  let ongoing :=
    if r.work != .modified || possible.isNone then .clear
    else if due.isSome then continuity today state
    else if continuity today state == .clear then .clear else .review
  applyAuthority a (combine (assessOn r due possible) ongoing)

-- §11.3(e) for a blocked submission, evaluated separately from an
-- ordinary failure to submit. Require evidence of a timely attempted route.
def blocked (v due today : Nat) (attempt : Disclosure) (usable : Bool)
    (aware restored : Option Nat) : Verdict :=
  if due > today || aware.any (· < attempt.day) ||
      restored.any (fun t => t < attempt.day || t > today) then .review
  else if timely v due usable {attempt with publicAccess := true} then
    continuity today (.interference aware restored)
  else .violation

-- No amount of time in private development triggers publication on its own.
theorem privateDevelopment (v : Nat) :
    assess {version := v, work := .modified} = .clear := by rfl

def commercial (v d : Nat) (reports : List Disclosure) : Release :=
  {version := v, work := .modified, events := [⟨v,d,.sale,none,false⟩], reports}

theorem saleDeadline (v d : Nat) :
    firstDay v false (commercial v d []).events = some d := by
  simp [firstDay, commercial, trigger]

theorem privateSaleFails (v d : Nat) :
    assess (commercial v d []) = .violation := by
  simp [assess, assessOn, commercial, checkDeadline, firstDay, trigger]

-- §11.3(f). This implication must fail to compile if the day check is removed.
theorem lateAloneFails (v d : Nat) (r : Disclosure) (late : d < r.day) :
    assess (commercial v d [r]) = .violation := by
  simp [assess, assessOn, commercial, checkDeadline, firstDay, trigger, timely, Nat.not_le.mpr late]

theorem otherVersionFails (v d : Nat) (r : Disclosure) (other : r.version ≠ v) :
    assess (commercial v d [r]) = .violation := by
  simp [assess, assessOn, commercial, checkDeadline, firstDay, trigger, timely, other]

theorem timelyForkPasses (v d t : Nat) (onTime : t ≤ d) :
    assess (commercial v d [⟨v,t,.fork,true,true,true,true,false⟩]) = .clear := by
  simp [assess, assessOn, commercial, checkDeadline, firstDay, trigger, timely, qualifies, onTime]

theorem firstOfTwo (v d e : Nat) (h : d ≤ e) :
    firstDay v false [⟨v,d,.sale,none,false⟩, ⟨v,e,.sale,none,false⟩] = some d := by
  simp [firstDay, trigger, Nat.min_eq_left h]

theorem exemptNoDuty (v d : Nat) :
    trigger ⟨v,d,.exempt,some true,false⟩ = some false := by rfl

theorem incompleteFails (usable : Bool) (r : Disclosure) (missing : r.complete = false) :
    qualifies usable r = false := by simp [qualifies, missing]

example : displaced true false true true = true := by decide

end RC3
