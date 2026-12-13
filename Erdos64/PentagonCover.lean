module

public import Erdos64.NearExit
public import Erdos64.FarExit
public import Erdos64.TerminalOpening

/-!
# Dyadic cycles through pentagon systems

No upper degree bound, triangle restriction, or smaller-order hypothesis is
needed. The exceptional block is used as the starting point of the path.
-/

@[expose] public section

namespace Erdos64
variable {V W : Type} {G : SimpleGraph V} {π : V → W}

private theorem far_pair (a : Fin 5) :
    ∃ b c : Fin 5, a ≠ b ∧ ¬pentagonNear a b ∧ a ≠ c ∧ ¬pentagonNear a c ∧ b ≠ c := by
  revert a; unfold pentagonNear; decide

private theorem opposite_edge {a b : Fin 5} (adj : pentagonNear a b) :
    ∃ c : Fin 5, a ≠ c ∧ ¬pentagonNear a c ∧ b ≠ c ∧ ¬pentagonNear b c := by
  revert a b; unfold pentagonNear; decide

/-- Shortcut the last two steps. The new path is as long as the original,
and its last block has a prescribed far link to the old departure corner. -/
private theorem PentagonTrace.shortcut {D : PentagonSystem G π} {r : W} {t : ℕ}
    (P : PentagonTrace D r t) (free : ¬HasDyadicCycle G)
    (full : ∀ b, b ≠ r → ∀ i, ∃ c j, b ≠ c ∧ G.Adj (D.node b i) (D.node c j))
    (long : ∀ t', PentagonTrace D r t' → t' ≤ t) (mod : t%3=0) :
    ∃ (x : W) (b c : Fin 5), pentagonNear (P.enter t) b ∧
      G.Adj (D.node (P.v t) b) (D.node x c) ∧ P.v t ≠ x ∧ P.v (t-2) ≠ x ∧
      ∀ d, c ≠ d → ¬pentagonNear c d →
        G.Adj (D.node x d) (D.node (P.v (t-2)) (P.leave (t-2))) := by
  have ht := P.pos
  obtain ⟨a,a',na,fa,na',fa',neq⟩ := far_pair (P.enter t)
  have ea := P.far_exit free full long mod a na fa
  have ea' := P.far_exit free full long mod a' na' fa'
  obtain ⟨S,st,_,old⟩ := P.shorten (by omega) a ea.symm
  have idx : t-1-1 = t-2 := by omega
  obtain ⟨v,l⟩ := old (t-2) le_rfl
  have ha : S.arrival a := by unfold arrival; rw [idx,v,l,st]; exact ea.symm
  have ha' : S.arrival a' := by unfold arrival; rw [idx,v,l,st]; exact ea'.symm
  obtain ⟨i,b,arr,near,⟨x,c,e,fresh⟩,next⟩ :=
    S.double_exit free full (by omega) ha ha' neq
  obtain ⟨U,u,uc,earlier⟩ := S.append x i b c arr
    ⟨near.ne,iff_of_false (not_not.mpr near) (by omega)⟩ e fresh
  have he := fresh (t-1) le_rfl
  have hx := fresh (t-2) (by omega)
  rw [st] at e he
  rw [v] at hx
  refine ⟨x,b,c,next _ na na' fa fa',e,he,hx,?_⟩
  intro d nd fd
  have maximal : ∀ m, PentagonTrace D r m → m ≤ t-1+1 :=
    fun m M => (long m M).trans (by omega)
  have e' := U.far_exit free full maximal (by omega) d
    (by rw [uc]; exact nd) (by rw [uc]; exact fd)
  obtain ⟨uv,ul⟩ := earlier (t-2) (by omega)
  rwa [u,show t-1+1-2=t-2 by omega,uv,ul,v,l] at e'

/-- It suffices to cover all five corners with links to other pentagons
of the system, with one exception where a single link suffices.
Vertices outside the system and further edges are allowed. -/
theorem PentagonSystem.linked [Fintype W] (D : PentagonSystem G π) (r : W)
    (start : ∃ w i j, r ≠ w ∧ G.Adj (D.node r i) (D.node w j))
    (full : ∀ b, b ≠ r → ∀ i, ∃ c j, b ≠ c ∧ G.Adj (D.node b i) (D.node c j)) :
    HasDyadicCycle G := by
  by_contra free
  obtain ⟨t,⟨P⟩,long⟩ := D.maxTrace r start
  have mod := P.forced_far free full long
  have ht := P.pos
  obtain ⟨x,b,c,hb,e,tx,cx,far⟩ := P.shortcut free full long mod
  have cy := P.link (t-2) (by omega)
  rw [show t-2+1=t-1 by omega] at cy
  have yt := P.last_arrival
  unfold PentagonTrace.arrival at yt
  have near : pentagonNear (P.enter (t-1)) (P.leave (t-1)) := by
    by_contra h
    have := (P.rule (t-1) (by omega) (by omega)).2.mp h
    omega
  have nd : P.v (t-2) ≠ P.v (t-1) := fun eq => by
    have := P.inj (t-2) (t-1) (by omega) (by omega) eq; omega
  have ct : P.v (t-2) ≠ P.v t := fun eq => by
    have := P.inj (t-2) t (by omega) le_rfl eq; omega
  -- The new endpoint could a priori be the skipped block. A far link
  -- from the corner opposite its old turn would give a square.
  have yx : P.v (t-1) ≠ x := by
    intro eq; subst x
    have ec : P.leave (t-1) = c := by
      by_contra h
      exact free (D.parallel P.off_prev hb.ne h yt.symm e)
    obtain ⟨d,nd',fd',nd'',fd''⟩ := opposite_edge near
    rw [ec] at nd'' fd''
    exact fd' (D.separate_links free nd.symm cy.symm (far d nd'' fd'') nd')
  obtain ⟨d,_,n,f,_⟩ := far_pair c
  exact free (D.short_square cy yt e (far d n f) nd P.off_prev.symm tx cx.symm ct yx
    rfl near hb n f)

/-- A spanning pentagon factor suffices, even with one vertex of degree two. -/
theorem pentagon_cover [Fintype V] [Fintype W] [Nonempty V] [DecidableRel G.Adj]
    (D : PentagonSystem G π) (cover : ∀ x, ∃ i, D.node (π x) i = x)
    (hd : degreeDeficit G ≤ 1) : HasDyadicCycle G := by
  by_contra free
  obtain ⟨r,⟨w,hw⟩,full⟩ := D.rooted_links cover hd free
  obtain ⟨ne,x,y,e,hx,hy⟩ := (SimpleGraph.map_adj' π G _ _).mp hw
  obtain ⟨i,hi⟩ := cover x
  obtain ⟨j,hj⟩ := cover y
  rw [hx] at hi
  rw [hy] at hj
  exact free (D.linked r ⟨w,i,j,ne,by rw [hi,hj]; exact e⟩ full)

/-- If deletion of the root leaves no dyadic cycle, the partition forces
a simple path between distinct terminals in the induced graph. -/
theorem pentagon_terminal_path [Fintype V] [Fintype W] [Nonempty V] [DecidableRel G.Adj]
    (D : PentagonSystem G π) (cover : ∀ x, ∃ i, D.node (π x) i = x)
    (hd : degreeDeficit G ≤ 1) (r : V) (free : ¬HasDyadicCycle (G.induce {v | v ≠ r})) :
    ∃ (k : ℕ) (x y : {v : V // v ≠ r}) (p : (G.induce {v | v ≠ r}).Walk x y),
      2 ≤ k ∧ G.Adj r x.val ∧ G.Adj r y.val ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k :=
  terminal_opening r (pentagon_cover D cover hd) free

end Erdos64
