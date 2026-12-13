module

public import Erdos64.PentagonFactor
public import Erdos64.NoTwo

/-!
# A near turn always permits extension

Two exits at nonadjacent corners lead to different blocks. If an exit
would immediately backtrack, use the second possible incoming link to
move that exit one step farther around the pentagon.
-/

@[expose] public section

namespace Erdos64

theorem pentagonNear.ne {a b : Fin 5} (h : pentagonNear a b) : a ≠ b := by
  intro e; subst b; unfold pentagonNear at h; omega

theorem pentagonNear.symm {a b : Fin 5} (h : pentagonNear a b) : pentagonNear b a := Or.symm h

namespace PentagonSystem

variable {V W : Type} {G : SimpleGraph V} {π : V → W} (D : PentagonSystem G π)

/-- Links at nonadjacent, distinct corners cannot have the same destination block. -/
theorem separate_links (free : ¬HasDyadicCycle G) {x y : W} (ne : x ≠ y)
    {a b i j : Fin 5} (e : G.Adj (D.node x a) (D.node y i))
    (f : G.Adj (D.node x b) (D.node y j)) (diff : a ≠ b) : pentagonNear a b := by
  by_cases h : i = j
  · subst j
    exact D.shared_near free (by rw [D.loc]; exact ne) diff e f
  exact (free (D.parallel ne diff h e f)).elim

end PentagonSystem

namespace PentagonTrace

variable {V W : Type} {G : SimpleGraph V} {π : V → W}
  {D : PentagonSystem G π} {r : W} {t : ℕ}

def arrival (P : PentagonTrace D r t) (a : Fin 5) : Prop :=
  G.Adj (D.node (P.v (t-1)) (P.leave (t-1))) (D.node (P.v t) a)

theorem last_arrival (P : PentagonTrace D r t) : P.arrival (P.enter t) := by
  have h := P.link (t-1) (by have := P.pos; omega)
  rw [Nat.sub_add_cancel P.pos] at h
  exact h

def new_exit (P : PentagonTrace D r t) (b : Fin 5) : Prop :=
  ∃ x c, G.Adj (D.node (P.v t) b) (D.node x c) ∧ ∀ i, i≤t → P.v i ≠ x

theorem off_start (P : PentagonTrace D r t) : P.v t ≠ r := by
  intro h
  have := P.inj t 0 le_rfl (Nat.zero_le _) (h.trans P.start.symm)
  have := P.pos
  omega

theorem off_prev (P : PentagonTrace D r t) : P.v t ≠ P.v (t-1) := by
  intro h
  have := P.inj t (t-1) le_rfl (by omega) h
  have := P.pos
  omega

variable (P : PentagonTrace D r t) (free : ¬HasDyadicCycle G)
  (full : ∀ b, b ≠ r → ∀ i, ∃ c j, b ≠ c ∧ G.Adj (D.node b i) (D.node c j))

include free full in
private theorem return_link {b : Fin 5} (no : ¬P.arrival b) (old : ¬P.new_exit b) :
    ∃ i c, i+1<t ∧ G.Adj (D.node (P.v t) b) (D.node (P.v i) c) := by
  obtain ⟨x,c,hx,e⟩ := full _ P.off_start b
  have back : ¬(∀ i, i≤t → P.v i ≠ x) := fun h => old ⟨x,c,e,h⟩
  push Not at back
  obtain ⟨i,hi,rfl⟩ := back
  have ni : i ≠ t := fun he => hx (congrArg P.v he.symm)
  by_cases h : i=t-1
  · subst i
    have he : c = P.leave (t-1) := by
      by_contra hne
      have d : b ≠ P.enter t := fun he => no (he.symm ▸ P.last_arrival)
      exact free (D.parallel P.off_prev d hne e P.last_arrival.symm)
    subst c
    exact (no e.symm).elim
  exact ⟨i,c,by omega,e⟩

include free full in
private theorem near_choice (mod : t%3≠0) {a a' b b' : Fin 5}
    (ea : P.arrival a) (ea' : P.arrival a') (h : pentagonNear a b)
    (h' : pentagonNear a' b') (nb : ¬P.arrival b) (nb' : ¬P.arrival b')
    (diff : b ≠ b') (far : ¬pentagonNear b b') : P.new_exit b ∨ P.new_exit b' := by
  by_contra! bad
  obtain ⟨i,c,hi,e⟩ := P.return_link free full nb bad.1
  obtain ⟨j,c',hj,e'⟩ := P.return_link free full nb' bad.2
  have ij : i≠j := by
    intro he; subst j
    exact far (D.separate_links free (fun eq => by
      have := P.inj t i le_rfl (by omega) eq; omega) e e' diff)
  exact P.no_two free i j hi hj ij a b c a' b' c' ea ⟨h.ne,iff_of_false (not_not.mpr h) mod⟩ e
    ea' ⟨h'.ne,iff_of_false (not_not.mpr h') mod⟩ e' diff

set_option synthInstance.maxSize 256 in
include free full in
/-- With two possible arrivals there is a fresh exit. It is adjacent to
the corner opposite both arrival points. -/
theorem double_exit (mod : t%3≠0) {a a' : Fin 5} (ea : P.arrival a) (ea' : P.arrival a')
    (diff : a ≠ a') :
    ∃ i b, P.arrival i ∧ pentagonNear i b ∧ P.new_exit b ∧
      ∀ u, u ≠ a → u ≠ a' → ¬pentagonNear u a → ¬pentagonNear u a' → pentagonNear u b := by
  have adj := D.separate_links free P.off_prev ea.symm ea'.symm diff
  have fact : ∀ a a' : Fin 5, pentagonNear a a' →
      ∃ b b' : Fin 5, pentagonNear a b ∧ pentagonNear a' b' ∧ b ≠ b' ∧
        ¬pentagonNear b b' ∧ a' ≠ b ∧ ¬pentagonNear a' b ∧ a ≠ b' ∧ ¬pentagonNear a b' ∧
        ∀ u, u ≠ a → u ≠ a' → ¬pentagonNear u a → ¬pentagonNear u a' →
          pentagonNear u b ∧ pentagonNear u b' := by unfold pentagonNear; decide
  obtain ⟨b,b',h,h',d,f,n,o,n',o',hh⟩ := fact a a' adj
  have no : ¬P.arrival b := fun e => o (D.separate_links free P.off_prev ea'.symm e.symm n)
  have no' : ¬P.arrival b' := fun e => o' (D.separate_links free P.off_prev ea.symm e.symm n')
  rcases P.near_choice free full mod ea ea' h h' no no' d f with e | e
  · exact ⟨a,b,ea,h,e,fun u x y z w => (hh u x y z w).1⟩
  · exact ⟨a',b',ea',h',e,fun u x y z w => (hh u x y z w).2⟩

include P free full in
/-- A longest path can end only at a scheduled far turn. -/
theorem forced_far (long : ∀ t', PentagonTrace D r t' → t' ≤ t) : t%3=0 := by
  by_contra mod
  have done {a b : Fin 5} (ea : P.arrival a) (h : pentagonNear a b) (ex : P.new_exit b) :
      False := by
    obtain ⟨x,c,e,fresh⟩ := ex
    obtain ⟨S⟩ := P.extend x a b c ea ⟨h.ne, iff_of_false (not_not.mpr h) mod⟩ e fresh
    have := long _ S
    omega
  by_cases alt : ∃ a, P.arrival a ∧ P.enter t ≠ a
  · obtain ⟨a,ea,ha⟩ := alt
    obtain ⟨_,_,e,h,hx,_⟩ := P.double_exit free full mod P.last_arrival ea ha
    exact done e h hx
  have fact : ∀ a : Fin 5, ∃ b b' : Fin 5, pentagonNear a b ∧ pentagonNear a b' ∧
      b ≠ b' ∧ ¬pentagonNear b b' := by unfold pentagonNear; decide
  obtain ⟨b,b',hb,hb',d,f⟩ := fact (P.enter t)
  rcases P.near_choice free full mod P.last_arrival P.last_arrival hb hb'
      (fun e => alt ⟨_,e,hb.ne⟩) (fun e => alt ⟨_,e,hb'.ne⟩) d f with h | h
  · exact done P.last_arrival hb h
  · exact done P.last_arrival hb' h

end PentagonTrace
end Erdos64
