import Grants
import Distribution
import Remedies
import Notice
import History

-- Acceptance examples for the full document, independent of the text generator.
namespace Book.Scenarios
open RC3

private def sale : Event := ⟨7, 20, .sale, none, false⟩
private def fork : Disclosure := ⟨7, 20, .fork, true, true, true, true, false⟩
private def sold : Release := commercial 7 20 []
private def posted : Release := commercial 7 20 [fork]
private def delivery : ExecutableTerms :=
  ⟨⟨true, true, true, true, true⟩, true, true, true, true, 0, 0, true⟩

-- §§1–2. A publisher cannot substitute control for the right to license.
example : controls false 5000 = false ∧ controls false 5001 = true := by decide
example : controls true 0 = true ∧
    offerScope .thisLicense false true (some 20) 20 = .unavailable ∧
    offerScope .thisLicense true false (some 20) 20 = .unavailable := by decide
example : grantEffective true true (some 20) 20 = true ∧
    grantEffective true true (some 21) 20 = false := by decide
example : offerScope .previousLicense false false none 20 = .outside ∧
    offerScope .fairUse false false none 20 = .outside := by decide
example : patentScope ⟨true, false, false, false, false⟩ = true ∧
    patentScope ⟨true, false, false, true, false⟩ = false := by decide

-- A. A private source offer to every buyer and no public source (§§2.7, 3.2, 11.3).
private def conditions (track : GrantTrack) (e : ExecutableTerms) (r : Release)
    (intact : Bool) :=
  grantConditions track (executableTerms e) (assess r) (inclusion .sourceLocation intact)

example : executableTerms delivery = .clear ∧
    conditions .copyright delivery sold true = .violation ∧
    conditions .patent delivery sold true = .clear ∧
    patentTerminationTrigger (executableTerms delivery) (assess sold) .clear = .review := by decide

-- B. A timely qualifying fork suffices without an alert. Failure to inform buyers
-- remains independently disqualifying even with that fork (§11.3(h)).
example : conditions .copyright delivery posted true = .clear ∧
    conditions .copyright {delivery with informed := false} posted true = .violation ∧
    conditions .patent {delivery with informed := false} posted true = .violation := by decide
example : assess {posted with reports := [{fork with exactBase := false}]} = .violation ∧
    assess {posted with reports := [{fork with official := false}]} = .violation := by decide
example : assess {posted with
    events := [sale, {sale with day := 22}],
    reports := [{fork with day := 21}]} = .violation := by decide
example : assess {sold with events := []} = .clear := by decide
example : assess {sold with events := [{sale with activity := .exempt}]} = .clear ∧
    assess {sold with events := [{sale with activity := .service}]} = .review ∧
    assess {sold with events := [{sale with activity := .service, material := some true}]} =
      .violation := by decide

-- §§3.3–4. A private confidentiality contract leaves a failed duty intact.
example : largerWorkTerms (executableTerms delivery) true true false = .clear ∧
    largerWorkTerms (executableTerms delivery) true true true = .violation := by decide
example : impossibility .bindingLaw (assess sold) true true true false = .clear ∧
    impossibility .privateContract (assess sold) true true true false = .violation ∧
    impossibility .uncertain (assess sold) true true true false = .review := by decide

-- C/D. History of every qualifying copy, observed on day 60 (§11.3(d–f)).
private def privatized : Loss := ⟨21, .intentional, some false, none, false, some 22⟩
private def host (day : Nat) : Loss := ⟨21, .outsideControl, some false, some 22, false, some day⟩
private def episode (loss : Loss) : History :=
  ⟨"seller", 60, true, [⟨7, .modified, true, [loss]⟩], [sale], [fork], true⟩

-- Verify each history is coherent before testing the forecast.
private def outcome (loss : Loss) : Option Verdict := do
  let h ← (episode loss).validate.toOption
  return (replay h).verdict

#guard outcome privatized == some .violation
#guard (replay (episode privatized)).versions.any (·.available == some true)
#guard outcome {privatized with retained := some true, restored := none} == some .clear
#guard outcome {privatized with cause := .unknown, retained := none} == some .review
#guard outcome (host 52) == some .clear
#guard outcome (host 53) == some .violation
#guard outcome {(host 53) with aware := none} == some .review

-- E. Distribution is covered in writing, modification is not. Conflicting
-- or otherwise unclassified authority stays unresolved for that act.
example : underAuthority .writtenByAll sold = .clear ∧
    underAuthority .standard sold = .violation ∧
    underAuthority .unresolved sold = .review := by decide

-- F. The recipient's election applies only to a real conflict for this copy.
example : underAuthority (.recipientDistribution true false true true) sold = .clear ∧
    underAuthority (.recipientDistribution true true true true) sold = .violation ∧
    underAuthority (.recipientDistribution true false true false) sold = .violation ∧
    underAuthority (.recipientService true false true true) sold = .review ∧
    assess sold = .violation := by decide

-- G. One affected Contributor. Notice on day 21 after a day 20 breach.
private def incident : Incident := ⟨20, .firstNonwillful, some 51, some 21, none⟩
example : cureStatus 50 incident = .terminated ∧ cureStatus 51 incident = .ongoing ∧
    cureStatus 52 {incident with compliant := some 52} = .review := by decide
example : cureStatus 111 {incident with notice := none} = .provisional ∧
    cureStatus 112 {incident with notice := none} = .ongoing := by decide
example : cureStatus 52 {incident with kind := .repeatAfterNotice} = .terminated ∧
    cureStatus 52 {incident with kind := .repeatWithoutNotice} = .review ∧
    cureStatus 52 {incident with kind := .willful, writing := some 52} = .ongoing := by decide
example : contributorStatus .initialClaim true 51 incident = .terminated ∧
    contributorStatus .counterclaim true 51 incident = .ongoing ∧
    survives .endUser true 19 20 = true ∧ survives .endUser true 21 20 = false ∧
    survives .distributor true 19 20 = false := by decide

-- §§9–10 and Exhibits A–B. A missing line fails even though it selects a default.
example : versionStatement .omitted = .violation ∧ versionAllowed .omitted .received = true ∧
    versionAllowed .omitted .subsequentCanonical = false ∧
    versionAllowed .orLater .subsequentCanonical = true ∧
    versionAllowed .orLater .other = false := by decide
example : incompatibilityNotice true false = .violation ∧ locationLines true false = .violation ∧
    locationLines true true = .clear := by decide

-- H. Missing or altered Exhibit C counts as not intact at each covered stage.
example : noticeDuty .holder .adoption true = .clear ∧
    noticeDuty .distributor .source true = .clear ∧
    noticeDuty .operator .sourceLocation true = .clear := by decide
example : noticeDuty .holder .adoption false = .violation ∧
    noticeDuty .distributor .source false = .violation ∧
    noticeDuty .operator .sourceLocation false = .violation ∧
    noticeDuty .agent .sourceLocation false = .clear ∧
    conditions .copyright delivery posted false = .violation ∧
    conditions .patent delivery posted false = .clear := by decide
example : advise none true true = .escalate ∧ advise (some true) true true = .escalate ∧
    advise none false true = .escalate ∧ advise (some true) false true = .eligible := by decide

end Book.Scenarios
