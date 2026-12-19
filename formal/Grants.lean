import Domain

namespace RC3

-- §1.14. Apply to each direction of control and to both links of common control.
def controls (managementPower : Bool) (ownershipBasisPoints : Nat) : Bool :=
  managementPower || ownershipBasisPoints > 5000

inductive Attachment where
  | exhibitA | spdx | missing
  deriving DecidableEq

-- §§1.4, 1.6, 1.7, 1.10, 1.13. Classify relative to the original source.
-- A portion inherits its category. Separate means independently authored.
inductive Form where
  | source | executable | modification | separate
  deriving DecidableEq

def covered (initial : Attachment) (form : Form) : Bool :=
  initial != .missing && form != .separate

-- §§10.1–2, Exhibit A. Omission still fails the instruction to state a choice.
inductive VersionLine where
  | only | orLater | omitted
  deriving DecidableEq

inductive VersionChoice where
  | received | subsequentCanonical | other
  deriving DecidableEq

def versionAllowed (line : VersionLine) (choice : VersionChoice) : Bool :=
  choice == .received || (line == .orLater && choice == .subsequentCanonical)

-- §§1.1–3, 1.9, 2.1–2, 11.4. One specific right and contribution.
-- Earlier grants remain independent. Repository stewardship is no input.
def grantEffective (validOffer licensable : Bool) (firstDistribution : Option Nat)
    (day : Nat) : Bool :=
  validOffer && licensable && firstDistribution.any (· ≤ day)
-- §§2.4, 2.6, 10.2, 11.4. Assess only a request under this license.
-- Outside means the model makes no finding on an independent legal basis.
inductive Basis where
  | thisLicense | previousLicense | fairUse

inductive Scope where
  | effective | unavailable | outside
  deriving DecidableEq

def offerScope (basis : Basis) (validOffer licensable : Bool)
    (firstDistribution : Option Nat) (day : Nat) : Scope :=
  match basis with
  | .previousLicense | .fairUse => .outside
  | .thisLicense =>
    if grantEffective validOffer licensable firstDistribution day then .effective else .unavailable

def versionStatement (line : VersionLine) : Verdict :=
  if line == .omitted then .violation else .clear

-- §10.4. initialB is the initial Contributor's choice. attached describes
-- this RC3 source distribution, which must carry forward that choice.
def incompatibilityNotice (initialB attached : Bool) : Verdict :=
  if initialB && !attached then .violation else .clear


-- §§1.11, 2.1(b), 2.3. claim covers the listed acts on the Contribution
-- or Contributor Version. Exclusions refer to the cause of infringement.
structure PatentFacts where
  claim : Bool
  removedCode : Bool
  thirdPartyModification : Bool
  combinationOutsideVersion : Bool
  infringedWithoutContribution : Bool

def patentScope (p : PatentFacts) : Bool :=
  p.claim && !(p.removedCode || p.thirdPartyModification ||
    p.combinationOutsideVersion || p.infringedWithoutContribution)

inductive GrantTrack where
  | copyright | patent

-- §2.7. distribution aggregates §§3.1–4 only. publication is §11.3,
-- inclusion is §11.7(a). A clear condition alone does not confer rights.
def grantConditions (track : GrantTrack) (distribution publication inclusion : Verdict) : Verdict :=
  match track with
  | .copyright => combine distribution (combine publication inclusion)
  | .patent => distribution

-- Q22. Does §5.1's "any" reach patents despite §2.7? Preserve that question
-- when there is no independent shared breach and the narrower track fails.
def patentTerminationTrigger (distribution publication inclusion : Verdict) : Verdict :=
  match distribution, grantConditions .copyright distribution publication inclusion with
  | .violation, _ => .violation
  | .clear, .clear => .clear
  | _, _ => .review

theorem noGrantBeforeDistribution (offer licensable : Bool) (first day : Nat)
    (early : day < first) : grantEffective offer licensable (some first) day = false := by
  simp [grantEffective, Option.any, Nat.not_le.mpr early]

theorem removedExcluded (p : PatentFacts) (h : p.removedCode = true) :
    patentScope p = false := by simp [patentScope, h]

theorem patentConditionsIndependent (d p i p' i' : Verdict) :
    grantConditions .patent d p i = grantConditions .patent d p' i' := rfl

theorem missingNoticePatentReview (publication : Verdict) :
    patentTerminationTrigger .clear publication .violation = .review := by
  cases publication <;> rfl

example : patentTerminationTrigger .clear .clear .clear = .clear := by decide
example : patentTerminationTrigger .violation .clear .violation = .violation := by decide
example : controls false 5000 = false := by decide
example : controls false 5001 = true := by decide
example : controls true 0 = true := by decide
example : covered .spdx .executable = true := by decide
example : covered .missing .source = false := by decide
example : covered .exhibitA .separate = false := by decide
example : versionAllowed .omitted .subsequentCanonical = false := by decide
example : versionAllowed .orLater .subsequentCanonical = true := by decide
example : versionAllowed .orLater .other = false := by decide
example : grantEffective true true (some 8) 8 = true := by decide
example : grantEffective true true (some 8) 7 = false := by decide
example : grantEffective false true (some 8) 8 = false := by decide
example : patentScope ⟨true, false, false, false, false⟩ = true := by decide
example : patentScope ⟨true, false, true, false, false⟩ = false := by decide
example : grantConditions .copyright .clear .violation .clear = .violation := by decide
example : grantConditions .patent .clear .violation .violation = .clear := by decide
example : grantConditions .patent .violation .clear .clear = .violation := by decide
example : versionStatement .omitted = .violation := by decide
example : versionStatement .only = .clear := by decide
example : incompatibilityNotice true false = .violation := by decide
example : incompatibilityNotice false false = .clear := by decide
example : incompatibilityNotice true true = .clear := by decide
example : offerScope .previousLicense false false none 30 = .outside := by decide
example : offerScope .fairUse false false none 30 = .outside := by decide
example : offerScope .thisLicense true false (some 10) 30 = .unavailable := by decide
example : offerScope .thisLicense true true (some 10) 30 = .effective := by decide
-- Exhibit A. Accuracy of completed locations is a supplied fact.
def locationLines (usable identified : Bool) : Verdict :=
  if usable && !identified then .violation else .clear

end RC3
