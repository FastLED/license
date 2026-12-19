import Domain

namespace RC3

-- §5.1. One violation with respect to one Contributor. Dates are whole
-- days. Evaluate during asOf with day 60 still open for notice.
inductive ViolationKind where
  | firstNonwillful | repeatAfterNotice | repeatWithoutNotice | willful

structure Incident where
  breach : Nat
  kind : ViolationKind
  compliant : Option Nat
  notice : Option Nat -- receipt of reasonable notice for this violation
  writing : Option Nat -- express reinstatement by this Contributor

inductive RightsStatus where
  | unaffected | terminated | provisional | ongoing | review
  deriving Repr, DecidableEq

private def observed (day : Nat) (event : Option Nat) : Option Nat :=
  event.filter (· ≤ day)

-- A late cure has no express rule ending provisional reinstatement.
-- Do not infer permanent termination or ongoing rights in that case.
def firstCure (asOf cure : Nat) (notice : Option Nat) : RightsStatus :=
  if asOf < cure then .terminated else
  match observed asOf notice with
  | some n => if cure ≤ n + 30 then .ongoing else .review
  | none => if cure + 60 < asOf then .ongoing else .provisional

def cureStatus (asOf : Nat) (i : Incident) : RightsStatus :=
  if asOf < i.breach then .unaffected
  else if [i.compliant, i.notice, i.writing].any (fun d => d.any (· < i.breach)) then .review
  else if (observed asOf i.writing).isSome then .ongoing
  else match i.kind, i.compliant with
    | .willful, _ | .repeatAfterNotice, _ | _, none => .terminated
    | .repeatWithoutNotice, some c => if asOf < c then .terminated else .review
    | .firstNonwillful, some c => firstCure asOf c i.notice

-- §5.2. Initial litigation alleging direct or indirect patent infringement
-- by a Contributor Version terminates §2.1 grants from all Contributors.
inductive PatentAction where
  | initialClaim | declaratory | counterclaim | crossclaim
  deriving DecidableEq

def patentTermination (action : PatentAction) (allegesVersion : Bool) : Bool :=
  action == .initialClaim && allegesVersion

def contributorStatus (action : PatentAction) (allegesVersion : Bool)
    (asOf : Nat) (i : Incident) : RightsStatus :=
  if patentTermination action allegesVersion then .terminated else cureStatus asOf i

-- §5.3. Use ordered instants here to distinguish acts on the same day.
-- valid means granted under this License by You or Your distributors.
inductive Recipient where
  | endUser | distributor | reseller
  deriving DecidableEq

def survives (recipient : Recipient) (valid : Bool) (grant termination : Nat) : Bool :=
  recipient == .endUser && valid && grant < termination

theorem timelyNoticeCure (day c n : Nat) (received : n ≤ day) (restored : c ≤ day)
    (timely : c ≤ n + 30) : firstCure day c (some n) = .ongoing := by
  simp [firstCure, observed, Option.filter, received, Nat.not_lt.mpr restored, timely]

theorem noNoticeOngoing (day c : Nat) (restored : c ≤ day) :
    firstCure day c none = .ongoing ↔ c + 60 < day := by
  simp [firstCure, observed, Nat.not_lt.mpr restored]

theorem prospectiveOnly (b day cure notice : Nat) (started : b ≤ day)
    (later : day < cure) (reasonable : b ≤ notice) :
    cureStatus day ⟨b, .firstNonwillful, some cure, some notice, none⟩ = .terminated := by
  have hc : b ≤ cure := by omega
  simp [cureStatus, observed, firstCure, Option.any, Nat.not_lt.mpr started,
    Nat.not_lt.mpr reasonable, Nat.not_lt.mpr hc, later]

theorem allContributorsTerminate (day : Nat) (i : Incident) :
    contributorStatus .initialClaim true day i = .terminated := rfl

private def first : Incident := ⟨10, .firstNonwillful, some 50, none, none⟩
example : cureStatus 9 first = .unaffected := by decide
example : cureStatus 49 first = .terminated := by decide
example : cureStatus 50 first = .provisional := by decide
example : cureStatus 110 first = .provisional := by decide
example : cureStatus 111 first = .ongoing := by decide
example : cureStatus 50 { first with notice := some 20 } = .ongoing := by decide
example : cureStatus 50 { first with notice := some 19 } = .review := by decide
example : cureStatus 50 { first with notice := some 60 } = .provisional := by decide
example : cureStatus 60 { first with notice := some 60 } = .ongoing := by decide
example : cureStatus 111 { first with kind := .repeatWithoutNotice } = .review := by decide
example : cureStatus 111 { first with kind := .repeatAfterNotice } = .terminated := by decide
example : cureStatus 111 { first with kind := .willful, writing := some 111 } = .ongoing := by decide
example : patentTermination .initialClaim true = true := by decide
example : patentTermination .counterclaim true = false := by decide
example : survives .endUser true 4 5 = true := by decide
example : survives .reseller true 4 5 = false := by decide
example : survives .endUser true 5 5 = false := by decide
example : cureStatus 110 { first with notice := some 110 } = .ongoing := by decide
example : cureStatus 111 { first with notice := some 9 } = .review := by decide
example : cureStatus 110 { first with kind := .willful, writing := some 111 } =
    .terminated := by decide
example : cureStatus 111 { first with compliant := none } = .terminated := by decide
example : patentTermination .initialClaim false = false := by decide
example : patentTermination .declaratory true = false := by decide
example : patentTermination .crossclaim true = false := by decide
example : survives .distributor true 4 5 = false := by decide
example : survives .endUser false 4 5 = false := by decide
end RC3
