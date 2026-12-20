import Clause
open RC3 Spike

def fork (v d : Nat) : Disclosure := ⟨v, d, .fork, true, true, true, true, false⟩
def sale (d : Nat) : Event := ⟨7, d, .sale, none, false⟩

def casesToCheck : List (String × Release) := [
  ("private", {version := 7, work := .modified}),
  ("undisclosed", commercial 7 20 []),
  ("sameDay", commercial 7 20 [fork 7 20]),
  ("late", commercial 7 20 [fork 7 21]),
  ("otherVersion", commercial 7 20 [fork 8 19]),
  ("between", {version := 7, work := .modified, events := [sale 1, sale 3], reports := [fork 7 2]}),
  ("unknown", {version := 7, work := .modified, events := [⟨7,20,.service,none,false⟩]})]

def results (rule : Rule) := casesToCheck.map fun (_, r) => evaluate rule r

def expected (sameDay between : Verdict) : List Verdict :=
  [.clear, .violation, sameDay, .violation, .violation, between, .review]

example : results base = expected .clear .violation := by decide
example : results ⟨.earliest, .strict⟩ = expected .violation .violation := by decide
example : results ⟨.latest, .inclusive⟩ = expected .clear .clear := by decide
example : results ⟨.latest, .strict⟩ = expected .violation .clear := by decide

-- A possible later sale could rescue an otherwise missed latest deadline.
def uncertainSale : Release :=
  { version := 7, work := .modified, reports := [fork 7 2],
    events := [sale 1, ⟨7, 3, .service, none, false⟩] }

example : evaluate ⟨.latest, .inclusive⟩ uncertainSale = .review := by decide
example : evaluate base uncertainSale = .violation := by decide
