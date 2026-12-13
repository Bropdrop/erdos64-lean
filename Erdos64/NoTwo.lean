module

public import Erdos64.TraceSuffix
public import Erdos64.BundleSquare

/-!
# Two different exits cannot both close at different earlier blocks

The possible suffixes have three or five blocks. The two closing
links together with two links of the trace form a four-block ring.
At the nearer target, a closing contact different from the usual
departure lies next to that departure while the usual arrival does
not. Thus all four turns have distinct contacts.
-/

@[expose] public section

namespace Erdos64

variable {V W : Type} {G : SimpleGraph V} {π : V → W}
    {D : PentagonSystem G π} {r : W} {t : ℕ}

theorem PentagonTrace.no_two (P : PentagonTrace D r t) (free : ¬HasDyadicCycle G)
    (i j : ℕ) (hi : i+1<t) (hj : j+1<t) (ne : i ≠ j)
    (a b c a' b' c' : Fin 5)
    (prev : G.Adj (D.node (P.v (t-1)) (P.leave (t-1))) (D.node (P.v t) a))
    (turn : a ≠ b ∧ (¬pentagonNear a b ↔ t%3=0))
    (e : G.Adj (D.node (P.v t) b) (D.node (P.v i) c))
    (prev' : G.Adj (D.node (P.v (t-1)) (P.leave (t-1))) (D.node (P.v t) a'))
    (turn' : a' ≠ b' ∧ (¬pentagonNear a' b' ↔ t%3=0))
    (e' : G.Adj (D.node (P.v t) b') (D.node (P.v j) c'))
    (diff : b ≠ b') : False := by
  have clash (l m : ℕ) (u v w z : Fin 5)
      (far : G.Adj (D.node (P.v t) u) (D.node (P.v l) v))
      (near : G.Adj (D.node (P.v t) w) (D.node (P.v m) z))
      (exits : u ≠ w)
      (hl : l+4=t ∧ v ≠ P.leave l ∧ t%3 ≠ 0)
      (hm : m+2=t ∧ (z = P.leave m ∨ (pentagonNear z (P.leave m) ∧ m%3 = 0))) :
      False := by
    have hturn := P.rule m (by omega) (by omega)
    have arrive : P.enter m ≠ z := by
      rcases hm.2 with he | ⟨adj,res⟩
      · exact hturn.1.trans_eq he.symm
      · intro eq
        rw [← eq] at adj
        exact hturn.2.mpr res adj
    have step := P.link (l+1) (by omega)
    rw [show l+1+1=m by omega] at step
    apply free
    refine D.link_square far (P.link l (by omega)) step near.symm
      ?_ ?_ ?_ ?_ ?_ ?_ exits.symm hl.2.1 (P.rule (l+1) (by omega) (by omega)).1 arrive
    all_goals
      intro eq
      have := P.inj _ _ (by omega) (by omega) eq
      omega
  rcases P.bad free i hi a b c prev turn e with h | h <;>
    rcases P.bad free j hj a' b' c' prev' turn' e' with h' | h'
  · omega
  · exact clash i j b c b' c' e e' diff h h'
  · exact clash j i b' c' b c e' e diff.symm h' h
  · omega

end Erdos64
