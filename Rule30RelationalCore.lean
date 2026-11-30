module

public import Mathlib.Tactic

@[expose] public section

/-!
# Generic relational calculus reused from the Rule30 repository

Source: studies/rule30-039/MonoidCore.lean
Pinned commit: e57295288aedc6f7c39af23c80a5246b61cd1dc7
Git blob: 86a18c4a5cbae7d76916e600164f38583aef2d3a
Full original file SHA256: 0152ec91a4e512c5c924a0a34cb9deae6760326aba937b894aee9383d377d4c7

The declarations below are copied verbatim from that pinned source: Rel,
compose, word, power, copies, comp_assoc, comp_start, comp_end, append,
blocks, copies_length, copies_at, and path, with their complete proofs.
The unrelated ClockGraph, paired-state automaton, and regular-language
parts are omitted. Only the imports are replaced by Mathlib.Tactic.

This reuse concerns exact composition of relations and its physical path
interpretation. It makes no Rule30-specific cellular-automaton assertion
about the graph-cover problem. Every retained proof is rechecked here.
-/

namespace Rule30Submission.ClockMonoid

variable {Q X : Type}
abbrev Rel (X : Type) := X → X → Prop

def compose (r s : Rel X) : Rel X := fun a c => ∃ b, r a b ∧ s b c

def word (E : Bool → Rel X) : List Bool → Rel X
  | [] => Eq
  | b::w => compose (E b) (word E w)

def power (R : Rel X) : Nat → Rel X
  | 0 => Eq
  | n+1 => compose R (power R n)

def copies (w : List Bool) : Nat → List Bool
  | 0 => []
  | n+1 => w ++ copies w n

private theorem comp_assoc (R S U : Rel X) : compose (compose R S) U = compose R (compose S U) := by
  funext a b; apply propext; constructor
  · rintro ⟨j,⟨i,p,q⟩,t⟩; exact ⟨i,p,j,q,t⟩
  · rintro ⟨i,p,j,q,t⟩; exact ⟨j,⟨i,p,q⟩,t⟩

private theorem comp_start (R : Rel X) : compose Eq R=R := by funext a b; simp [compose]
private theorem comp_end (R : Rel X) : compose R Eq=R := by funext a b; simp [compose]

/-- Concatenating clocks multiplies their exact Boolean relations. -/
theorem append (E : Bool → Rel X) (u v : List Bool) : word E (u++v)=compose (word E u) (word E v) := by
  induction u with
  | nil => exact (comp_start _).symm
  | cons b u ih => simp only [List.cons_append,word,ih,comp_assoc]

theorem blocks (E : Bool → Rel X) (w : List Bool) (n : Nat) :
    word E (copies w n)=power (word E w) n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [copies,append,ih]; rfl

@[simp] theorem copies_length (w : List Bool) (n : Nat) : (copies w n).length=w.length*n := by
  induction n with
  | zero => simp [copies]
  | succ n ih => simp only [copies,List.length_append,ih,Nat.mul_succ];omega

theorem copies_at (w : List Bool) (hw : 0<w.length) (n i : Nat) (cap : i<(copies w n).length) :
    (copies w n)[i]=w[i%w.length]'(Nat.mod_lt _ hw) := by
  induction n generalizing i with
  | zero => simp [copies] at cap
  | succ n ih =>
    simp only [copies,List.getElem_append]
    split
    next h => simp [Nat.mod_eq_of_lt h]
    next h =>
      rw [ih (i-w.length) (by simpa [copies] using (show i-w.length < (copies w n).length by simp only [copies,List.length_append] at cap; omega))]
      have eq : (i-w.length)%w.length=i%w.length := by
        rw [←Nat.add_mod_right (i-w.length) w.length, Nat.sub_add_cancel (by omega)]
      simp [eq]

/-- A relational word represents precisely a sequence of physical letter edges. -/
theorem path (A : Bool → Rel X) (w : List Bool) (a b : X) :
    word A w a b ↔ ∃ u : Nat → X, u 0=a ∧ u w.length=b ∧
      ∀ i (h : i<w.length), A w[i] (u i) (u (i+1)) := by
  induction w generalizing a with
  | nil =>
    constructor
    · intro h; exact ⟨fun _=>a,rfl,h,by simp⟩
    · rintro ⟨u,p,q,_⟩; exact p.symm.trans q
  | cons c w ih =>
    constructor
    · rintro ⟨j,head,tail⟩
      obtain ⟨u,u0,u1,steps⟩ := (ih j).mp tail
      let v : Nat → X | 0=>a | i+1=>u i
      refine ⟨v,rfl,u1,?_⟩
      intro i h
      cases i with
      | zero => simpa [v,u0] using head
      | succ i => exact steps i (by simpa using h)
    · rintro ⟨u,u0,u1,steps⟩
      refine ⟨u 1,?_,(ih (u 1)).mpr ⟨fun i=>u (i+1),rfl,u1,?_⟩⟩
      · have at0 : A c (u 0) (u 1) := steps 0 (by simp)
        simpa only [u0] using at0
      · intro i hi; exact steps (i+1) (by simpa using hi)

end Rule30Submission.ClockMonoid

#print axioms Rule30Submission.ClockMonoid.path
#print axioms Rule30Submission.ClockMonoid.append
#print axioms Rule30Submission.ClockMonoid.blocks
