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
  deriving Repr, DecidableEq, Lean.FromJson, Lean.ToJson

structure Event where
  version : Nat
  day : Nat
  activity : Activity
  material : Option Bool := none
  retired : Bool := false
  deriving Repr, Lean.FromJson, Lean.ToJson

inductive Work where
  | modified | unchanged | independent | ambiguous
  deriving Repr, DecidableEq, Lean.FromJson, Lean.ToJson

inductive Route where
  | pullRequest | fork | patch | alternate
  deriving Repr, DecidableEq, Lean.FromJson, Lean.ToJson

structure Disclosure where
  version : Nat
  day : Nat
  route : Route
  publicAccess : Bool
  complete : Bool
  official : Bool
  exactBase : Bool := false
  described : Bool := false
  deriving Repr, Lean.FromJson, Lean.ToJson

-- All known events of one operator. Each release assessment selects one version.
structure Release where
  version : Nat
  work : Work
  events : List Event := []
  reports : List Disclosure := []
  upstreamUsable : Bool := true
  deriving Repr, Lean.FromJson, Lean.ToJson

-- Q7 never invents a distribution date. Q25 derives the deadline from events.
def ordered (days : List Nat) : Bool :=
  (days.zip (days.drop 1)).all fun (a,b) => a <= b

def Release.validate (r : Release) : Except String Release := do
  unless ordered (r.events.map Event.day) && ordered (r.reports.map Disclosure.day) do
    throw "out_of_order"
  return r

structure DistributionQuery where
  version : Nat
  day : Nat
  source1 : Option Nat
  source2 : Option Nat
  deriving Lean.FromJson, Lean.ToJson

structure PublishQuery where
  authorized : Option Bool
  confidential : Bool
  ready : Bool
  deriving Lean.FromJson, Lean.ToJson

-- Derived decoders ignore unknown keys and can read absent options as null.
-- Require a lossless round trip, including every field inside nested arrays.
open Lean in
def strictJson (α : Type) [FromJson α] [ToJson α] (j : Json) : Except String α := do
  let body := Json.obj ((← j.getObj?).erase "query")
  let value : α ← fromJson? body
  unless toJson value == body do throw "unexpected_fields"
  return value

end RC3
