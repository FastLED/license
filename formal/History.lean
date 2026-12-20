import Reciprocity

namespace RC3

inductive Cause where
  | intentional | outsideControl | unknown
  deriving DecidableEq, Lean.FromJson, Lean.ToJson

-- One episode across *all* copies of this version. Retained means a
-- verified complete public copy survived, including any unmerged delta.
-- Restored is the verified republication day of the same complete material.
structure Loss where
  day : Nat
  cause : Cause
  retained : Option Bool
  aware : Option Nat
  unaware : Bool  -- positive evidence of no awareness through restoration/asOf
  restored : Option Nat
  deriving Lean.FromJson, Lean.ToJson

structure VersionHistory where
  version : Nat
  work : Work
  evidenceComplete : Bool  -- disclosure and availability record through asOf
  losses : List Loss
  deriving Lean.FromJson, Lean.ToJson

structure History where
  operator : String
  asOf : Nat
  inventoryComplete : Bool
  versions : List VersionHistory
  events : List Event
  reports : List Disclosure
  upstreamUsable : Bool
  deriving Lean.FromJson, Lean.ToJson

private def publicationFor (h : History) (v : Nat) (r : Disclosure) : Bool :=
  r.version == v && qualifies h.upstreamUsable r

def History.validate (h : History) : Except String History := do
  if h.operator.trimAscii.isEmpty then throw "missing_operator"
  unless (h.versions.map (·.version)).Nodup do throw "duplicate_version"
  for dates in [h.events.map Event.day, h.reports.map Disclosure.day] do
    unless ordered dates do throw "out_of_order"
    if dates.any (· > h.asOf) then throw "future_event"
  for v in h.versions do
    if v.losses.isEmpty then continue
    let pubs := h.reports.filter (publicationFor h v.version)
    let mut nextDay := some 0
    for l in v.losses do
      -- A second outage cannot restart the clock for an unresolved one.
      unless nextDay.any (· ≤ l.day) && pubs.any (·.day ≤ l.day) do
        throw "invalid_loss_order"
      unless ordered ([l.day] ++ l.aware.toList ++ l.restored.toList ++ [h.asOf]) do
        throw "invalid_outage_dates"
      if (l.aware.isSome && l.unaware) ||
          (l.cause != .outsideControl && (l.aware.isSome || l.unaware)) then
        throw "invalid_awareness"
      if l.retained == some true then
        if l.restored.isSome then throw "no_outage_to_restore"
        nextDay := some l.day
      else
        if pubs.any (fun r => l.day < r.day && r.day < l.restored.getD (h.asOf + 1)) then
          throw "conflicting_publication"
        nextDay := l.restored
  return h

def decodeHistory (j : Lean.Json) : Except String History := do
  (← strictJson History j).validate

structure VersionResult where
  version : Nat
  firstDay : Option Nat
  possibleDay : Option Nat
  initial : Verdict
  continuity : Verdict
  available : Option Bool
  grace : Bool
  verdict : Verdict
  deriving Lean.ToJson

structure HistoryResult where
  scope : String
  operator : String
  asOf : Nat
  inventoryComplete : Bool
  versions : List VersionResult
  verdict : Verdict
  deriving Lean.ToJson

private def Loss.outcome (l : Loss) (today : Nat) : Verdict :=
  match l.retained, l.cause with
  | some true, _ => .clear
  | none, _ | _, .unknown => .review
  | some false, .intentional => .violation
  | some false, .outsideControl =>
    if l.unaware then .clear
    else continuity today (.interference l.aware l.restored)

-- A pre-sale loss resolved before the first event creates no continuity
-- duty. Keep a loss spanning that date and every subsequent breach.
private def applies (l : Loss) (due : Option Nat) : Bool :=
  due.any fun d => d ≤ l.day || !l.restored.any (· ≤ d)

private def evaluate (h : History) (v : VersionHistory) : VersionResult := Id.run do
  let r : Release := ⟨v.version, v.work, h.events, h.reports, h.upstreamUsable⟩
  let due := firstDay r.version false r.events
  let possible := firstDay r.version true r.events
  let (initial, baseline, available) : Verdict × Verdict × Option Bool :=
    if !v.evidenceComplete then (.review, .review, none) else
    let current := match v.losses.getLast? with
      | none => some (h.reports.any (publicationFor h v.version))
      | some l => if l.restored.isSome then some true else l.retained
    (assessOn r due possible, .clear, current)
  let mut ongoing := baseline
  let mut grace := false
  for l in v.losses do
    unless v.work == .modified && applies l possible do continue
    let result := l.outcome h.asOf
    let certain := applies l due
    if result != .clear then
      ongoing := combine ongoing (if certain then result else .review)
    else if certain && l.retained == some false && l.restored.isNone then
      grace := true
  return ⟨v.version, due, possible, initial, ongoing, available, grace, combine initial ongoing⟩

-- No selector. Include unclassified references even when the inventory
-- claims completeness. This evaluates ordinary §11.3 duties only. §5.1
-- notice and reinstatement need separate Contributor-specific evidence.
def replay (h : History) : HistoryResult :=
  let refs := (h.events.map Event.version ++ h.reports.map Disclosure.version).eraseDups
  let missing := refs.filter fun n => !h.versions.any (·.version == n)
  let all := h.versions ++ missing.map fun n => ⟨n, .ambiguous, false, []⟩
  let versions := all.map (evaluate h)
  let complete := h.inventoryComplete && missing.isEmpty
  let verdict := versions.foldl (fun a v => combine a v.verdict) (if complete then .clear else .review)
  ⟨"rc3.history", h.operator, h.asOf, complete, versions, verdict⟩

end RC3
