import Permission
import Cases

namespace Spike.Permission
open RC3

def missed := commercial 7 20 []
def onTime := commercial 7 20 [fork 7 20]
def uncertain : Release :=
  { version := 7, work := .modified, events := [⟨7,20,.service,none,false⟩] }

def fact (kind : Evidence) : Claim := ⟨⟨1, 7, .distribute⟩, kind⟩

def testAct (actor : Nat) (act : Act) (r : Release) :=
  decideAct policy actor act r (fact .holders) false

example : testAct 1 .distribute missed = ⟨.clear, .holders⟩ := by decide
example : testAct 1 .modify missed = ⟨.violation, .ordinary⟩ := by decide
example : testAct 1 .distribute (commercial 8 20 []) = ⟨.violation, .ordinary⟩ := by decide
example : testAct 2 .distribute missed = ⟨.violation, .ordinary⟩ := by decide

def kinds := [Evidence.absent, .partialSignatures, .oral, .holders, .delegate, .unknown]
def histories := [onTime, missed, uncertain]

def matrix (p : Policy) := kinds.map fun k =>
  (k, histories.map fun r => decideAct p 1 .distribute r (fact k) false)

def ordinary : List Decision :=
  [⟨.clear, .ordinary⟩, ⟨.violation, .ordinary⟩, ⟨.review, .ordinary⟩]

example : matrix policy = [
    (.absent, ordinary), (.partialSignatures, ordinary), (.oral, ordinary),
    (.holders, List.replicate 3 ⟨.clear, .holders⟩),
    (.delegate, List.replicate 3 ⟨.clear, .delegate⟩),
    (.unknown, List.replicate 3 ⟨.review, .unresolved⟩)] := by decide

example : decideAct policy 1 .distribute missed (fact .absent) true =
    ⟨.violation, .ordinary⟩ := by decide
example : decideAct { policy with delegated := false } 1 .distribute missed
    (fact .delegate) false = ⟨.violation, .ordinary⟩ := by decide
end Spike.Permission
