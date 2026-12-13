module

public import Erdos64.PentagonTrace
public import Erdos64.TraceSuffix
public import Erdos64.PentagonFactor

/-!
# Forcing the far exits of a longest pentagon path

When the schedule requires a nonadjacent exit, each such corner is linked
to the departure corner two steps earlier. The assertion concerns the
specified incoming link, even if another is available.
-/

@[expose] public section

namespace Erdos64

variable {V W : Type} {G : SimpleGraph V} {π : V → W}
  {D : PentagonSystem G π} {r : W} {t : ℕ}

theorem PentagonTrace.far_exit (P : PentagonTrace D r t) (free : ¬HasDyadicCycle G)
    (full : ∀ b, b ≠ r → ∀ i, ∃ c j, b ≠ c ∧ G.Adj (D.node b i) (D.node c j))
    (long : ∀ t', PentagonTrace D r t' → t' ≤ t) (mod : t%3 = 0)
    (b : Fin 5) (diff : P.enter t ≠ b) (far : ¬pentagonNear (P.enter t) b) :
    G.Adj (D.node (P.v t) b) (D.node (P.v (t-2)) (P.leave (t-2))) := by
  have ht := P.pos
  have off : P.v t ≠ r := by
    intro h
    have := P.inj t 0 le_rfl (by omega) (h.trans P.start.symm)
    omega
  obtain ⟨x, c, hx, e⟩ := full (P.v t) off b
  have prev := P.link (t-1) (by omega)
  rw [Nat.sub_add_cancel ht] at prev
  have turn : P.enter t ≠ b ∧ (¬pentagonNear (P.enter t) b ↔ t%3 = 0) :=
    ⟨diff, iff_of_true far mod⟩
  have back : ∃ s, s ≤ t ∧ P.v s = x := by
    by_contra! fresh
    obtain ⟨S⟩ := P.extend x _ _ _ prev turn e fresh
    have := long _ S
    omega
  obtain ⟨s, hs, rfl⟩ := back
  have earlier : s+1 < t := by
    by_contra h
    have ne : s ≠ t := fun he => hx (congrArg P.v he.symm)
    rw [show s = t-1 by omega] at hx e
    by_cases eq : c = P.leave (t-1)
    · rw [eq] at e
      exact far (D.shared_near free (by rw [D.loc]; exact hx) diff prev.symm e)
    · exact free (D.parallel hx diff (Ne.symm eq) prev.symm e)
  rcases P.bad free s earlier _ _ _ prev turn e with ⟨_, _, h⟩ | ⟨h, eq | ⟨_, h'⟩⟩
  · exact (h mod).elim
  · rw [eq, show s = t-2 by omega] at e
    exact e
  · omega

end Erdos64
