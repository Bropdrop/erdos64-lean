module

public import Erdos64.PentagonArcs
public import Erdos64.PentagonSum

/-!
# Lifting a ring of pairwise disjoint pentagons

Consecutive linking edges may meet at a common corner. That visit then
contributes exactly one vertex. Distinct corners give two possible arcs.
-/

@[expose] public section

namespace Erdos64

structure PentagonSystem {V W : Type} (G : SimpleGraph V) (π : V → W) where
  node : W → Fin 5 → V
  loc : ∀ b i, π (node b i) = b
  inj : ∀ b, Function.Injective (node b)
  sides : ∀ b i j, pentagonNear i j → G.Adj (node b i) (node b j)

variable {V W : Type} {G : SimpleGraph V} {π : V → W}

structure PentagonRun (D : PentagonSystem G π) (n : ℕ) where
  block : ℕ → W
  enter : ℕ → Fin 5
  leave : ℕ → Fin 5
  distinct : ∀ i j, i<n → j<n → block i=block j → i=j
  link : ∀ i, i<n → G.Adj (D.node (block i) (leave i))
    (D.node (block ((i+1)%n)) (enter ((i+1)%n)))

namespace PentagonRun

variable {D : PentagonSystem G π} {n : ℕ} (R : PentagonRun D n)

def valid (i w : ℕ) : Prop :=
  (R.enter i = R.leave i → w = 1) ∧
  (R.enter i ≠ R.leave i → pentagonWeight (R.enter i) (R.leave i) w)

theorem realize (w : ℕ → ℕ) (good : ∀ i, i<n → R.valid i (w i))
    (hn : 3 ≤ ∑ i ∈ Finset.range n, w i) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = ∑ i ∈ Finset.range n, w i := by
  classical
  have arc (i : ℕ) : ∃ p : ℕ → Fin 5, i<n → p 0 = R.enter i ∧ p (w i-1) = R.leave i ∧
      (∀ j k, j < w i → k < w i → p j = p k → j = k) ∧
      ∀ j, j+1 < w i → pentagonNear (p j) (p (j+1)) := by
    by_cases hi : i<n
    · by_cases h : R.enter i = R.leave i
      · have := (good i hi).1 h
        exact ⟨fun _ => R.enter i, fun _ => ⟨rfl, h, by intros; omega, by intros; omega⟩⟩
      · obtain ⟨p, hp⟩ := pentagon_arc _ _ h _ ((good i hi).2 h)
        exact ⟨p, fun _ => hp⟩
    · exact ⟨fun _ => 0, fun h => (hi h).elim⟩
  choose p hp using arc
  let T : VariableRing G π n := {
    length := w
    pos := by
      intro i hi
      by_cases h : R.enter i = R.leave i
      · rw [(good i hi).1 h]; decide
      have hw := (good i hi).2 h
      by_cases he : pentagonNear (R.enter i) (R.leave i)
      · have := hw.1 he; omega
      · have := hw.2 he; omega
    vertex := fun i j => D.node (R.block i) (p i j)
    within := fun _ _ _ _ => (D.loc _ _).trans (D.loc _ _).symm
    separate := fun i j hi hj e => R.distinct i j hi hj
      ((D.loc _ _).symm.trans (e.trans (D.loc _ _)))
    inj := fun i hi j k hj hk e => (hp i hi).2.2.1 j k hj hk (D.inj _ e)
    inside := fun i hi j hj => D.sides _ _ _ ((hp i hi).2.2.2 j hj)
    across := by
      intro i hi
      rw [(hp i hi).2.1, (hp _ (Nat.mod_lt (i+1) (by omega : 0<n))).1]
      exact R.link i hi
  }
  exact T.exists_isCycle_of_sum hn

/-- Even a two-block ring is allowed here. Its two links use distinct corners. -/
theorem scaled (hn : 2 ≤ n) (h3 : ¬3 ∣ n) (turn : ∀ i, i<n → R.enter i ≠ R.leave i) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ (p.length = n*2 ∨ p.length = n*4) := by
  obtain ⟨w, hw, hlen⟩ := pentagon_sum_of_not_dvd h3
    (fun i => pentagonNear (R.enter i) (R.leave i))
  obtain ⟨v,p,hp,h⟩ := R.realize w
    (fun i hi => ⟨fun e => (turn i hi e).elim, fun _ => hw i hi⟩) (by omega)
  exact ⟨v,p,hp,by rw [h]; exact hlen⟩

end PentagonRun

/-- Independent links between the same two pentagons force a four- or eight-cycle. -/
theorem PentagonSystem.parallel (D : PentagonSystem G π) {b c : W} (h : b ≠ c)
    {i j k l : Fin 5} (h1 : i ≠ j) (h2 : k ≠ l)
    (e : G.Adj (D.node b i) (D.node c k)) (e' : G.Adj (D.node b j) (D.node c l)) :
    HasDyadicCycle G := by
  let R : PentagonRun D 2 := {
    block := fun t => if t = 0 then b else c
    enter := fun t => if t = 0 then j else k
    leave := fun t => if t = 0 then i else l
    distinct := by
      intro s t hs ht he
      split at he <;> split at he <;> first | omega | exact (h he).elim | exact (h he.symm).elim
    link := by
      intro t ht
      rcases (show t=0 ∨ t=1 by omega) with rfl | rfl
      · exact e
      · exact e'.symm
  }
  have ht : ∀ t, t<2 → R.enter t ≠ R.leave t := by
    intro t ht
    rcases (show t=0 ∨ t=1 by omega) with rfl | rfl
    · exact h1.symm
    · exact h2
  obtain ⟨v,p,hp,hp' | hp'⟩ := R.scaled (by decide) (by decide) ht
  · exact ⟨2,v,p,by decide,hp,hp'⟩
  · exact ⟨3,v,p,by decide,hp,hp'⟩

end Erdos64
