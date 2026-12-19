import Lean.Data.Json

namespace RC3

inductive Verdict where
  | clear | violation | review
  deriving Repr, DecidableEq, Inhabited, Lean.ToJson

def combine : Verdict → Verdict → Verdict
  | .violation, _ | _, .violation => .violation
  | .review, _ | _, .review => .review
  | _, _ => .clear

inductive Role where
  | holder | operator | agent | distributor
  deriving Repr, DecidableEq, Inhabited

-- §11.1. Day numbers are calendar days at the principal place of business.
-- A sale includes a lease or transfer for value. Service, internal and funding
-- events already have consideration. Only qualifying exemptions use exempt.
inductive Activity where
  | sale | service | internalUse | tiedFunding | exempt
  deriving Repr, DecidableEq, Lean.FromJson

structure Event where
  version : Nat
  day : Nat
  activity : Activity
  material : Option Bool := none
  retired : Bool := false
  deriving Repr, Lean.FromJson

inductive Work where
  | modified | unchanged | independent | ambiguous
  deriving Repr, DecidableEq, Lean.FromJson

inductive Route where
  | pullRequest | fork | patch | alternate
  deriving Repr, DecidableEq, Lean.FromJson

structure Disclosure where
  version : Nat
  day : Nat
  route : Route
  publicAccess : Bool
  complete : Bool
  official : Bool
  exactBase : Bool := false
  described : Bool := false
  deriving Repr, Lean.FromJson

-- All known events of one operator. Each release assessment selects one version.
structure Release where
  version : Nat
  work : Work
  events : List Event := []
  reports : List Disclosure := []
  upstreamUsable : Bool := true
  deriving Repr, Lean.FromJson

-- Q7 never invents a distribution date. Q25 derives the deadline from events.
def ordered (days : List Nat) : Bool :=
  (days.zip (days.drop 1)).all fun (a,b) => a <= b

def Release.validate (r : Release) : Except String Release := do
  unless ordered (r.events.map Event.day) && ordered (r.reports.map Disclosure.day) do
    throw "out_of_order"
  return r

inductive Query where
  | release (r : Release)
  | distribution (version day : Nat) (one two : Option Nat)
  | publish (authorized : Option Bool) (confidential ready : Bool)

open Lean in
def decode (j : Json) : Except String Query := do
  match ← j.getObjValAs? String "query" with
  | "release" =>
    for key in ["events", "reports", "upstreamUsable"] do
      let _ ← j.getObjVal? key
    let r : Release ← fromJson? j
    return .release (← r.validate)
  | "distribution" =>
    let v ← j.getObjValAs? Nat "version"
    unless v == 1 || v == 2 do throw "unsupported_version"
    return .distribution v (← j.getObjValAs? Nat "day")
      (← j.getObjValAs? (Option Nat) "source1") (← j.getObjValAs? (Option Nat) "source2")
  | "publish" =>
    return .publish (← j.getObjValAs? (Option Bool) "authorized")
      (← j.getObjValAs? Bool "confidential") (← j.getObjValAs? Bool "ready")
  | _ => throw "unsupported_query"

end RC3
