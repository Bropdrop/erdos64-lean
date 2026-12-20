import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Data.Finset.Prod

/-! The two cycles in a crossing and the resulting packing of short ordered
contact pairs. Constructing the segments from a labelled rim and showing
that two occurrences are separated on that rim are in CONTACTS.md. -/
namespace OzzyContacts
open SimpleGraph Finset
variable {V : Type*} {G : SimpleGraph V}

/-- Four successive pieces, counting each join as the last arrival of
the incoming piece. The last piece counts the starting point. -/
def Circuit (G : SimpleGraph V) (n : ℕ) : Prop :=
  ∃ a b c d : V, ∃ p : G.Walk a b, ∃ q : G.Walk b c,
    ∃ r : G.Walk c d, ∃ s : G.Walk d a,
    (p.support.tail ++ q.support.tail ++ r.support.tail ++ s.support.tail).Nodup ∧
    3 ≤ n ∧ p.length + q.length + r.length + s.length = n

theorem realize {n : ℕ} (pieces : Circuit G n) :
    ∃ x : V, ∃ w : G.Walk x x, w.IsCycle ∧ w.length = n := by
  obtain ⟨a,b,c,d,p,q,r,s,nd,bound,len⟩ := pieces
  let w := ((p.append q).append r).append s
  have wl : w.length = n := by simpa only [w, Walk.length_append] using len
  have nonempty : ¬ w.Nil := by
    intro h
    have := Walk.length_eq_zero_iff.mpr h
    omega
  refine ⟨a,w,Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_,by omega⟩,wl⟩
  rw [Walk.isPath_def,Walk.support_tail_of_not_nil w nonempty]
  simpa only [w,Walk.tail_support_append] using nd

def Longest (G : SimpleGraph V) (n : ℕ) : Prop :=
  ∀ x : V, ∀ w : G.Walk x x, w.IsCycle → w.length ≤ n

def Avoids (G : SimpleGraph V) : Prop :=
  ∀ x : V, ∀ w : G.Walk x x, w.IsCycle → ∀ k : ℕ, w.length ≠ 2^k

/-- The detours have total length t, and the two short arcs total h. -/
theorem exchange {n h t : ℕ} (maximal : Longest G n) (free : Avoids G)
    (long : Circuit G (n-h+t)) (short : Circuit G (h+t)) :
    t ≤ h ∧ ∀ k : ℕ, h+t ≠ 2^k := by
  obtain ⟨a,p,hp,lp⟩ := realize long
  obtain ⟨b,q,hq,lq⟩ := realize short
  have := maximal a p hp
  exact ⟨by omega, fun k eq => free b q hq k (lq.trans eq)⟩

/-- A repeated ordered pair of labels would give these two circuits.
Only the total detour length needs a lower bound. -/
def Repeat (G : SimpleGraph V) (n d : ℕ) : Prop :=
  ∃ h t : ℕ, h ≤ 2*d ∧ 2*d ≤ t ∧ Circuit G (n-h+t) ∧ Circuit G (h+t)

theorem strict {n d : ℕ} (maximal : Longest G n) (free : Avoids G)
    (dup : Repeat G n d) : ∀ k : ℕ, d ≠ 2^k := by
  obtain ⟨h,t,small,large,long,short⟩ := dup
  obtain ⟨le,avoid⟩ := exchange maximal free long short
  intro k eq
  apply avoid (k+2)
  rw [pow_add]
  omega

/-- The same capacity holds for a non-power cutoff d if every repeat
has detour sum strictly above twice the cutoff. -/
theorem capacity {I A : Type*} [Fintype A] {n d : ℕ} (arcs : Finset I)
    (labels : I → A × A)
    (distinct : ∀ i ∈ arcs, (labels i).1 ≠ (labels i).2)
    (maximal : Longest G n) (free : Avoids G)
    (cross : ∀ i ∈ arcs, ∀ j ∈ arcs, i ≠ j → labels i = labels j →
      ∃ h t : ℕ, h ≤ 2*d ∧ (2*d < t ∨ (2*d ≤ t ∧ ∃ k : ℕ, d = 2^k)) ∧
        Circuit G (n-h+t) ∧ Circuit G (h+t)) :
    arcs.card ≤ Fintype.card A * Fintype.card A - Fintype.card A := by
  classical
  have maps : Set.MapsTo labels (↑arcs) (↑(univ : Finset A).offDiag) :=
    fun i hi => mem_offDiag.mpr ⟨mem_univ _, mem_univ _, distinct i hi⟩
  have inj : Set.InjOn labels (↑arcs) := by
    intro i hi j hj eq
    by_contra ne
    obtain ⟨h,t,b,lb,long,short⟩ := cross i hi j hj ne eq
    rcases lb with more | ⟨large,k,pow⟩
    · have := (exchange maximal free long short).1
      omega
    · exact strict maximal free ⟨h,t,b,large,long,short⟩ k pow
  simpa only [offDiag_card, card_univ] using card_le_card_of_injOn labels maps inj

end OzzyContacts
