module

public import Erdos64.PentagonExpansion

/-!
# Four pentagons joined by specified links

The choice of link can depend on the path under consideration.
Four visits with distinct contacts use the scaling lemma. When one
visit uses a single corner, two adjacent turns and a nonadjacent
turn supply the remaining seven vertices of an eight-cycle.
-/

@[expose] public section

namespace Erdos64.PentagonSystem

variable {V W : Type} {G : SimpleGraph V} {π : V → W}

private def fourSlots {α : Type} (a b c d : α) (i : ℕ) : α :=
  if i = 0 then a else if i = 1 then b else if i = 2 then c else d

private theorem slots (i : ℕ) (hi : i < 4) :
    i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by omega

private theorem fourRun (D : PentagonSystem G π) {x y z w : W} {a b c d e f g h : Fin 5}
    (xy : G.Adj (D.node x b) (D.node y c)) (yz : G.Adj (D.node y d) (D.node z e))
    (zw : G.Adj (D.node z f) (D.node w g)) (wx : G.Adj (D.node w h) (D.node x a))
    (nxy : x ≠ y) (nyz : y ≠ z) (nzw : z ≠ w) (nwx : w ≠ x)
    (nxz : x ≠ z) (nyw : y ≠ w) :
    ∃ R : PentagonRun D 4, R.enter = fourSlots a c e g ∧ R.leave = fourSlots b d f h := by
  refine ⟨{
    block := fourSlots x y z w
    enter := fourSlots a c e g
    leave := fourSlots b d f h
    distinct := ?_
    link := ?_
  }, rfl, rfl⟩
  · intro i j hi hj eq
    rcases slots i hi with rfl | rfl | rfl | rfl <;>
      rcases slots j hj with rfl | rfl | rfl | rfl <;>
      first
      | rfl
      | exact (nxy eq).elim
      | exact (nyz eq).elim
      | exact (nzw eq).elim
      | exact (nwx eq).elim
      | exact (nxz eq).elim
      | exact (nyw eq).elim
      | exact (nxy eq.symm).elim
      | exact (nyz eq.symm).elim
      | exact (nzw eq.symm).elim
      | exact (nwx eq.symm).elim
      | exact (nxz eq.symm).elim
      | exact (nyw eq.symm).elim
  · intro i hi
    rcases slots i hi with rfl | rfl | rfl | rfl
    · exact xy
    · exact yz
    · exact zw
    · exact wx

theorem link_square (D : PentagonSystem G π) {x y z w : W} {a b c d e f g h : Fin 5}
    (xy : G.Adj (D.node x b) (D.node y c)) (yz : G.Adj (D.node y d) (D.node z e))
    (zw : G.Adj (D.node z f) (D.node w g)) (wx : G.Adj (D.node w h) (D.node x a))
    (nxy : x ≠ y) (nyz : y ≠ z) (nzw : z ≠ w) (nwx : w ≠ x)
    (nxz : x ≠ z) (nyw : y ≠ w)
    (ha : a ≠ b) (hc : c ≠ d) (he : e ≠ f) (hg : g ≠ h) : HasDyadicCycle G := by
  obtain ⟨R,enter,leave⟩ := D.fourRun xy yz zw wx nxy nyz nzw nwx nxz nyw
  have turns : ∀ i, i < 4 → R.enter i ≠ R.leave i := by
    rw [enter,leave]
    intro i hi
    rcases slots i hi with rfl | rfl | rfl | rfl
    · exact ha
    · exact hc
    · exact he
    · exact hg
  obtain ⟨v,p,hp,hp' | hp'⟩ := R.scaled (by decide) (by decide) turns
  · exact ⟨3,v,p,by decide,hp,hp'⟩
  · exact ⟨4,v,p,by decide,hp,hp'⟩

theorem short_square (D : PentagonSystem G π) {x y z w : W} {a b c d e f g h : Fin 5}
    (xy : G.Adj (D.node x b) (D.node y c)) (yz : G.Adj (D.node y d) (D.node z e))
    (zw : G.Adj (D.node z f) (D.node w g)) (wx : G.Adj (D.node w h) (D.node x a))
    (nxy : x ≠ y) (nyz : y ≠ z) (nzw : z ≠ w) (nwx : w ≠ x)
    (nxz : x ≠ z) (nyw : y ≠ w)
    (ha : a = b) (hc : pentagonNear c d) (he : pentagonNear e f)
    (hg : g ≠ h) (far : ¬pentagonNear g h) : HasDyadicCycle G := by
  obtain ⟨R,enter,leave⟩ := D.fourRun xy yz zw wx nxy nyz nzw nwx nxz nyw
  let weights : ℕ → ℕ := fourSlots 1 2 2 3
  have near {u v : Fin 5} (h : pentagonNear u v) : u ≠ v ∧ pentagonWeight u v 2 := by
    refine ⟨?_, fun _ => .inl rfl, fun hn => (hn h).elim⟩
    unfold pentagonNear at h
    omega
  have good : ∀ i, i < 4 → R.valid i (weights i) := by
    intro i hi
    unfold PentagonRun.valid
    rw [enter,leave]
    rcases slots i hi with rfl | rfl | rfl | rfl
    · exact ⟨fun _ => rfl, fun h => (h ha).elim⟩
    · exact ⟨fun h => ((near hc).1 h).elim, fun _ => (near hc).2⟩
    · exact ⟨fun h => ((near he).1 h).elim, fun _ => (near he).2⟩
    · exact ⟨fun hn => (hg hn).elim, fun _ => ⟨fun h => (far h).elim, fun _ => .inl rfl⟩⟩
  have total : ∑ i ∈ Finset.range 4, weights i = 8 := by
    simp [Finset.sum_range_succ,weights,fourSlots]
  obtain ⟨v,p,hp,hp'⟩ := R.realize weights good (by omega)
  exact ⟨3,v,p,by decide,hp,hp'.trans total⟩

end Erdos64.PentagonSystem
