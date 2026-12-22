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

-- RC4 draft §5.1 + §2.7 proportionate termination & cure model (#30, #31).
-- Keeps RC3 untouched while formalizing MPL-2.0/GPLv3-aligned reinstatement:
--   - Removes the undefined "willful" cliff and the vacuous already-compliant sentence.
--   - Eliminates silent/unreachable-Contributor limbo (60-day silence -> ongoing).
--   - Gives Contributors explicit written final-termination authority on repeat
--     violations or late cures (Day 31+ after notice), while protecting timely first cures.
--   - Explicitly aligns §5.1 termination scope with §2.7 grant tracks.
namespace RC4
open RC3

inductive ViolationKind where
  | first | repeatAfterNotice
  deriving Repr, DecidableEq

inductive TermClass where
  | distribution       -- §§3.1–3.4: conditions of both copyright and patent grants (§2.7)
  | reciprocityOrNotice -- §§11.3, 11.7(a): conditions of copyright grant only (§2.7)
  deriving Repr, DecidableEq

structure Incident where
  breach : Nat
  kind : ViolationKind
  compliant : Option Nat
  complianceNotice : Option Nat  -- written notice of compliance sent to this Contributor
  notice : Option Nat            -- reasonable notice of this non-compliance
  finalTermination : Option Nat  -- explicit written final termination by this Contributor
  writing : Option Nat           -- express written reinstatement by this Contributor
  deriving Repr, DecidableEq

private def observed (day : Nat) (event : Option Nat) : Option Nat :=
  event.filter (· ≤ day)

-- Proportionate RC4 §5.1 cure evaluation for a single Contributor (#30, Round 3):
-- - First notice: already compliant or cured within 30 days -> ongoing (immune to veto).
-- - First breach without notice: ongoing 60 days after compliance.
-- - Repeat breach or Day-31+ late cure: ongoing 60 days after compliance + written notice
--   of compliance, unless Contributor explicitly and finally terminates in writing (either
--   before or within 60 days after compliance notice).
def cureStatus (asOf : Nat) (i : Incident) : RightsStatus :=
  if asOf < i.breach then .unaffected
  else if [i.compliant, i.complianceNotice, i.notice, i.finalTermination, i.writing].any
      (fun d => d.any (· < i.breach)) then .review
  else if (observed asOf i.writing).isSome then .ongoing
  else match i.compliant with
    | none => .terminated
    | some c =>
      if asOf < c then .terminated
      else
        let noticed := observed asOf i.notice
        let protectedFirst := i.kind == .first && match noticed with
          | some n => decide (c ≤ n + 30)
          | none => false
        if protectedFirst then .ongoing
        else
          let isRepeatOrLate := i.kind == .repeatAfterNotice || match noticed with
            | some n => decide (n + 30 < c)
            | none => false
          if !isRepeatOrLate then
            if c + 60 < asOf then .ongoing else .provisional
          else
            match observed asOf i.complianceNotice with
            | none =>
              if (observed asOf i.finalTermination).isSome then .terminated
              else .provisional
            | some cn =>
              let anchor := max c cn
              let finalized := match observed asOf i.finalTermination with
                | some ft => decide (ft ≤ anchor + 60)
                | none => false
              if finalized then .terminated
              else if anchor + 60 < asOf then .ongoing
              else .provisional

inductive GrantKind where
  | copyright | patent
  deriving Repr, DecidableEq

-- §2.7 + §5.1 track alignment: breaches of §§11.3 or 11.7(a) affect copyright only.
def trackStatus (term : TermClass) (track : GrantKind) (asOf : Nat) (i : Incident) :
    RightsStatus :=
  match term, track with
  | .reciprocityOrNotice, .patent => .unaffected
  | _, _ => cureStatus asOf i

-- Per-Contributor isolation across a multi-Contributor work.
def multiStatus (asOf : Nat) (entries : List (Nat × Incident)) (cid : Nat) : RightsStatus :=
  match entries.find? (fun p => p.1 == cid) with
  | none => .unaffected
  | some (_, inc) => cureStatus asOf inc

-- Protected first-notice cure (including cure before notice or within 30 days of notice)
-- always reinstates ongoing rights regardless of any attempted finalTermination.
theorem firstNoticeProtected (asOf b c n : Nat) (ft : Option Nat)
    (hb : b ≤ asOf) (hbc : b ≤ c) (hbn : b ≤ n) (hft : ft.all (b ≤ ·))
    (hc : c ≤ asOf) (hn : n ≤ asOf) (timely : c ≤ n + 30) :
    cureStatus asOf ⟨b, .first, some c, none, some n, ft, none⟩ = .ongoing := by
  cases ft with
  | none =>
    simp [cureStatus, observed, Option.filter, Option.any, Nat.not_lt.mpr hb,
      Nat.not_lt.mpr hbc, Nat.not_lt.mpr hbn, Nat.not_lt.mpr hc, hn, timely]
  | some d =>
    have hbd : b ≤ d := of_decide_eq_true hft
    simp [cureStatus, observed, Option.filter, Option.any, Nat.not_lt.mpr hb,
      Nat.not_lt.mpr hbc, Nat.not_lt.mpr hbn, Nat.not_lt.mpr hbd, Nat.not_lt.mpr hc, hn, timely]

-- No permanent silent/unreachable-Contributor limbo: even for repeat violations or late
-- cures, once You both become compliant and send written complianceNotice, 60 days of
-- Contributor silence converts provisional reinstatement to ongoing.
theorem noSilentLimbo (asOf b c cn : Nat) (k : ViolationKind) (n : Option Nat)
    (hbc : b ≤ c) (hbcn : b ≤ cn) (hn : n.all (b ≤ ·))
    (after60 : max c cn + 60 < asOf) :
    cureStatus asOf ⟨b, k, some c, some cn, n, none, none⟩ = .ongoing := by
  have hb : b ≤ asOf := by omega
  have hc : c ≤ asOf := by omega
  have hcn : cn ≤ asOf := by omega
  have hc60 : c + 60 < asOf := by omega
  cases n with
  | none =>
    cases k <;> simp [cureStatus, observed, Option.filter, Option.any, Nat.not_lt.mpr hb,
      Nat.not_lt.mpr hbc, Nat.not_lt.mpr hbcn, Nat.not_lt.mpr hc, hcn, hc60, after60]
  | some d =>
    have hbd : b ≤ d := of_decide_eq_true hn
    cases k <;> simp [cureStatus, observed, Option.filter, Option.any, Nat.not_lt.mpr hb,
      Nat.not_lt.mpr hbc, Nat.not_lt.mpr hbcn, Nat.not_lt.mpr hbd, Nat.not_lt.mpr hc,
      hcn, hc60, after60]

-- Closing the silent repeat-offender pardon: without sending complianceNotice, a repeat
-- violator stays provisional and cannot silently convert to ongoing.
theorem repeatSilentWithoutNoticeStaysProvisional (asOf b c : Nat) (n : Option Nat)
    (hbc : b ≤ c) (hn : n.all (b ≤ ·)) (hc : c ≤ asOf) :
    cureStatus asOf ⟨b, .repeatAfterNotice, some c, none, n, none, none⟩ = .provisional := by
  have hb : b ≤ asOf := by omega
  cases n with
  | none =>
    simp [cureStatus, observed, Option.filter, Option.any, Nat.not_lt.mpr hb,
      Nat.not_lt.mpr hbc, Nat.not_lt.mpr hc]
  | some d =>
    have hbd : b ≤ d := of_decide_eq_true hn
    simp [cureStatus, observed, Option.filter, Option.any, Nat.not_lt.mpr hb,
      Nat.not_lt.mpr hbc, Nat.not_lt.mpr hbd, Nat.not_lt.mpr hc]

-- Repeat violations CAN be finally terminated by explicit written notice (either before
-- or within 60 days after compliance notice), remaining terminated until express writing.
theorem repeatExplicitFinalTermination (asOf b c cn ft : Nat) (n : Option Nat)
    (hbc : b ≤ c) (hbcn : b ≤ cn) (hftb : b ≤ ft) (hn : n.all (b ≤ ·))
    (hc : c ≤ asOf) (hcn : cn ≤ asOf) (hft_obs : ft ≤ asOf) (inWindow : ft ≤ max c cn + 60) :
    cureStatus asOf ⟨b, .repeatAfterNotice, some c, some cn, n, some ft, none⟩ = .terminated := by
  have hb : b ≤ asOf := by omega
  cases n with
  | none =>
    simp [cureStatus, observed, Option.filter, Option.any, Nat.not_lt.mpr hb,
      Nat.not_lt.mpr hbc, Nat.not_lt.mpr hbcn, Nat.not_lt.mpr hftb, Nat.not_lt.mpr hc,
      hcn, hft_obs, inWindow]
  | some d =>
    have hbd : b ≤ d := of_decide_eq_true hn
    simp [cureStatus, observed, Option.filter, Option.any, Nat.not_lt.mpr hb,
      Nat.not_lt.mpr hbc, Nat.not_lt.mpr hbcn, Nat.not_lt.mpr hbd, Nat.not_lt.mpr hftb,
      Nat.not_lt.mpr hc, hcn, hft_obs, inWindow]

-- Late cure (Day 31+ after notice) with explicit finalTermination (before or within 60 days
-- after compliance notice) terminates until express writing.
theorem lateCureExplicitFinalTermination (asOf b c cn n ft : Nat)
    (hbc : b ≤ c) (hbcn : b ≤ cn) (hbn : b ≤ n) (hftb : b ≤ ft)
    (hc : c ≤ asOf) (hcn : cn ≤ asOf) (hn : n ≤ asOf) (hft_obs : ft ≤ asOf)
    (late : n + 30 < c) (inWindow : ft ≤ max c cn + 60) :
    cureStatus asOf ⟨b, .first, some c, some cn, some n, some ft, none⟩ = .terminated := by
  have hb : b ≤ asOf := by omega
  have notTimely : ¬ c ≤ n + 30 := by omega
  simp [cureStatus, observed, Option.filter, Option.any, Nat.not_lt.mpr hb,
    Nat.not_lt.mpr hbc, Nat.not_lt.mpr hbcn, Nat.not_lt.mpr hbn, Nat.not_lt.mpr hftb,
    Nat.not_lt.mpr hc, hcn, hn, hft_obs, late, notTimely, inWindow]

-- Prospective only: acts committed during [breach, cure) remain terminated even if
-- cured later, preserving accrued claims for earlier unlicensed acts.
theorem prospectiveOnly (asOf b c : Nat) (k : ViolationKind) (n ft : Option Nat)
    (started : b ≤ asOf) (beforeCure : asOf < c)
    (hn : n.all (b ≤ ·)) (hft : ft.all (b ≤ ·)) :
    cureStatus asOf ⟨b, k, some c, none, n, ft, none⟩ = .terminated := by
  have hbc : b ≤ c := by omega
  cases n with
  | none =>
    cases ft with
    | none =>
      simp [cureStatus, observed, Option.any, Nat.not_lt.mpr started, Nat.not_lt.mpr hbc,
        beforeCure]
    | some f =>
      have hbf : b ≤ f := of_decide_eq_true hft
      simp [cureStatus, observed, Option.any, Nat.not_lt.mpr started, Nat.not_lt.mpr hbc,
        Nat.not_lt.mpr hbf, beforeCure]
  | some d =>
    have hbd : b ≤ d := of_decide_eq_true hn
    cases ft with
    | none =>
      simp [cureStatus, observed, Option.any, Nat.not_lt.mpr started, Nat.not_lt.mpr hbc,
        Nat.not_lt.mpr hbd, beforeCure]
    | some f =>
      have hbf : b ≤ f := of_decide_eq_true hft
      simp [cureStatus, observed, Option.any, Nat.not_lt.mpr started, Nat.not_lt.mpr hbc,
        Nat.not_lt.mpr hbd, Nat.not_lt.mpr hbf, beforeCure]

-- §2.7 / §5.1 alignment theorem: reciprocity or Exhibit C breach never terminates patents.
theorem patentUnaffectedByReciprocityBreach (asOf : Nat) (i : Incident) :
    trackStatus .reciprocityOrNotice .patent asOf i = .unaffected := rfl

-- Multi-Contributor isolation: terminating Contributor A does not alter Contributor B.
theorem multiContributorIsolation (asOf cA cB : Nat) (iA iB : Incident) (hne : cA ≠ cB) :
    multiStatus asOf [(cA, iA), (cB, iB)] cB = cureStatus asOf iB := by
  have hbeq : (cA == cB) = false := beq_false_of_ne hne
  simp [multiStatus, List.find?, hbeq]

-- Concrete decision checks across all #30 & Round-3 acceptance scenarios.
private def rc4First : Incident := ⟨10, .first, some 50, none, none, none, none⟩
example : cureStatus 9 rc4First = .unaffected := by decide
example : cureStatus 49 rc4First = .terminated := by decide
example : cureStatus 50 rc4First = .provisional := by decide
example : cureStatus 110 rc4First = .provisional := by decide
example : cureStatus 111 rc4First = .ongoing := by decide
-- Cure before notice arrives (cured Day 50, notice Day 60): protected ongoing even vs finalTermination!
example : cureStatus 60 { rc4First with notice := some 60, finalTermination := some 60 } = .ongoing := by decide
-- Cure within 30 days of first notice (notice Day 20, cured Day 50): protected even vs finalTermination!
example : cureStatus 50 { rc4First with notice := some 20, finalTermination := some 50 } = .ongoing := by decide
-- Late cure Day 31 (notice Day 19, cured Day 50): stays provisional without complianceNotice, ongoing 60d after complianceNotice!
example : cureStatus 111 { rc4First with notice := some 19 } = .provisional := by decide
example : cureStatus 111 { rc4First with notice := some 19, complianceNotice := some 50 } = .ongoing := by decide
-- Late cure Day 31 with pre-cure explicit final termination Day 40: stays terminated after Day 50 cure!
example : cureStatus 50 { rc4First with notice := some 19, complianceNotice := some 50, finalTermination := some 40 } = .terminated := by decide
-- Late cure Day 31 with post-cure explicit final termination Day 80: terminated until express writing!
example : cureStatus 80 { rc4First with notice := some 19, complianceNotice := some 50, finalTermination := some 80 } = .terminated := by decide
example : cureStatus 90 { rc4First with notice := some 19, complianceNotice := some 50, finalTermination := some 80, writing := some 90 } = .ongoing := by decide
-- Repeat breach without complianceNotice stays provisional (no silent repeat-offender pardon)!
example : cureStatus 111 { rc4First with kind := .repeatAfterNotice } = .provisional := by decide
-- Repeat breach WITH complianceNotice and silent/unreachable Contributor: ongoing after 60 days!
example : cureStatus 111 { rc4First with kind := .repeatAfterNotice, complianceNotice := some 50 } = .ongoing := by decide
-- Repeat breach with explicit final termination: terminated until express writing!
example : cureStatus 70 { rc4First with kind := .repeatAfterNotice, complianceNotice := some 50, finalTermination := some 70 } = .terminated := by decide
-- Continued non-compliance (compliant := none): stays terminated!
example : cureStatus 200 { rc4First with compliant := none } = .terminated := by decide
-- Track scope alignment (§2.7 + §5.1):
example : trackStatus .reciprocityOrNotice .patent 49 rc4First = .unaffected := by decide
example : trackStatus .reciprocityOrNotice .copyright 49 rc4First = .terminated := by decide
example : trackStatus .distribution .patent 49 rc4First = .terminated := by decide

end RC4
