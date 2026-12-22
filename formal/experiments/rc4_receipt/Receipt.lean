import Lean.Data.Json

-- Experimental receipt pilot. No changes to RC3 or authority to upload.
namespace Pilot

-- Classification of this act only. Permission requires independent authority
-- from every necessary rightsholder and does not excuse a different act.
inductive Scope where
  | commercial | exempt | permitted
  deriving Lean.ToJson, Lean.FromJson

structure Receipt where
  project : String
  version : String  -- digest of the reconstructed version
  recordId : String
  acceptedAt : Nat
  fullSource : Bool
  exactBase : Bool  -- retained exact base verified against the delta
  complete : Bool   -- all dependencies and changes, including unmerged ones
  buildInfo : Bool
  publicAccess : Bool
  independent : Bool
  authorized : Bool -- affirmative authority to publish this payload
  backup : Bool
  failed : Bool     -- documented failure of the official route
  queued : Bool     -- durable notice was queued, even if later delivered
  deliveredAt : Option Nat
  deriving Lean.ToJson, Lean.FromJson

structure Act where
  scope : Scope
  project : String
  version : String
  firstSale : Nat -- first monetization, same clock as receipt and audit
  asOf : Nat
  receipt : Option Receipt
  available : Bool -- independent observation at audit time
  deriving Lean.ToJson, Lean.FromJson

inductive Delivery where
  | absent | pending | confirmed
  deriving DecidableEq, Lean.ToJson, Lean.FromJson

inductive Verdict where
  | outside | fail | pending | pass | review
  deriving DecidableEq, Lean.ToJson, Lean.FromJson

structure Result where
  deposit : Bool
  delivery : Delivery
  available : Bool
  verdict : Verdict
  deriving DecidableEq, Lean.ToJson, Lean.FromJson

def Act.validate (a : Act) : Except String Act := do
  if a.firstSale > a.asOf then throw "future_sale"
  if let some r := a.receipt then
    if r.acceptedAt > a.asOf then throw "future_receipt"
    if r.deliveredAt.any (fun t => t < r.acceptedAt || t > a.asOf) then
      throw "invalid_delivery_time"
  return a

-- Opaque machine IDs in the pilot, restricted to visible ASCII.
private def identifier (s : String) : Bool :=
  !s.isEmpty && s.toList.all (fun c => '!' ≤ c && c ≤ '~')

def Receipt.matchesAct (r : Receipt) (a : Act) : Bool :=
  identifier r.project && identifier r.version && identifier r.recordId &&
  r.project == a.project && r.version == a.version

-- A matching receipt can prove delivery even if its deposit is deficient.
private def Receipt.evidence (r : Receipt) (a : Act) : Bool × Delivery :=
  if !r.matchesAct a then (false, .absent) else
  let deposit := r.authorized && r.publicAccess && r.independent &&
    r.complete && (r.fullSource || r.exactBase) && r.buildInfo &&
    decide (r.acceptedAt ≤ a.firstSale)
  let delivery : Delivery :=
    if r.deliveredAt.isSome then .confirmed else if r.queued then .pending else .absent
  (deposit, delivery)

def Receipt.timelyDeposit (r : Receipt) (a : Act) : Bool :=
  (r.evidence a).1

def Receipt.delivery (r : Receipt) (a : Act) : Delivery :=
  (r.evidence a).2

-- The deadline applies to acceptance and ordinary delivery. Late confirmation can
-- resolve a pending backup. A queue alone never proves delivery.
def decideReceipt (a : Act) (r : Receipt) (deposit : Bool) (delivery : Delivery) : Verdict :=
  let validRoute := if r.backup then r.failed && r.queued
                    else !r.deliveredAt.any (· > a.firstSale)
  if !deposit || !validRoute then .fail
  else if delivery == .confirmed then (if a.available then .pass else .review)
  else if r.backup && delivery == .pending then .pending
  else .fail

-- Current loss leaves past evidence intact and does not establish intent.
def assess (a : Act) : Result :=
  let (deposit, delivery) := (a.receipt.map (·.evidence a)).getD (false, .absent)
  let verdict := match a.scope, a.receipt with
    | .commercial, some r => decideReceipt a r deposit delivery
    | .commercial, none => .fail
    | _, _ => .outside
  ⟨deposit, delivery, a.available, verdict⟩

theorem missingReceipt (a : Act) :
    (assess { a with scope := .commercial, receipt := none }).verdict = .fail := by rfl

theorem missingRetention (a : Act) (r : Receipt) (lost : r.independent = false) :
    (assess { a with scope := .commercial, receipt := some r }).verdict = .fail := by
  simp [assess, decideReceipt, Receipt.evidence, apply_ite Prod.fst, lost]

theorem lateReceipt (a : Act) (r : Receipt) (late : a.firstSale < r.acceptedAt) :
    (assess { a with scope := .commercial, receipt := some r }).verdict = .fail := by
  simp [assess, decideReceipt, Receipt.evidence, apply_ite Prod.fst, Nat.not_le.mpr late]

-- The result consumers act on must never treat an accepted deposit or a
-- queued notice alone as a completed, currently accessible disclosure.
theorem passRequiresEvidence (a : Act) (ok : (assess a).verdict = .pass) :
    (assess a).deposit = true ∧ (assess a).delivery = .confirmed ∧ a.available = true := by
  simp only [assess, decideReceipt] at *
  split at ok <;> simp_all
  grind

theorem wrongVersion (a : Act) (r : Receipt) (wrong : r.version ≠ a.version) :
    (assess { a with scope := .commercial, receipt := some r }).verdict = .fail := by
  simp [assess, decideReceipt, Receipt.evidence, Receipt.matchesAct, wrong]

theorem unauthorizedFails (a : Act) (r : Receipt) (unauth : r.authorized = false) :
    (assess { a with scope := .commercial, receipt := some r }).verdict = .fail := by
  simp [assess, decideReceipt, Receipt.evidence, apply_ite Prod.fst, unauth]

theorem pendingNeverPasses (a : Act) (r : Receipt) (undelivered : r.deliveredAt = none) :
    (assess { a with scope := .commercial, receipt := some r }).verdict ≠ .pass := by
  intro h
  have ev := passRequiresEvidence { a with scope := .commercial, receipt := some r } h
  have hd := ev.2.1
  simp [assess, Receipt.evidence, undelivered] at hd
  split at hd
  · cases hd
  · cases hq : r.queued <;> simp [hq] at hd

theorem exemptOutsideOnly (a : Act) :
    (assess { a with scope := .exempt, receipt := none }).verdict = .outside ∧
    (assess { a with scope := .commercial, receipt := none }).verdict = .fail := by
  exact ⟨rfl, rfl⟩
end Pilot
