module

public import Erdos64.TriangleDegree
public import Erdos64.DetourExpansion
public import Erdos64.TerminalOpening

/-!
# A reduction by disjoint triangles with unrestricted degrees

Each fibre is a singleton or a clique with at least three vertices.
For the deficit estimate we impose an upper bound of three. Consecutive
visits in the quotient cannot both use a single vertex of their fibre
when the two ends of each external link are not both branching.
-/

@[expose] public section

namespace Erdos64

variable {V W : Type} {G : SimpleGraph V} {π : V → W}

def TriangleFibers (G : SimpleGraph V) (π : V → W) : Prop :=
  ∀ x y, π x = π y → x ≠ y → G.Adj x y ∧
    ∃ z, π z = π x ∧ G.Adj x z ∧ G.Adj z y

/-- At x there are edges out to at least two different other fibres. -/
def branchesAt (G : SimpleGraph V) (π : V → W) (x : V) : Prop :=
  ∃ y z, G.Adj x y ∧ G.Adj x z ∧ π x ≠ π y ∧ π x ≠ π z ∧ π y ≠ π z

def separatedBranches (G : SimpleGraph V) (π : V → W) : Prop :=
  ∀ x y, G.Adj x y → π x ≠ π y → ¬(branchesAt G π x ∧ branchesAt G π y)

/-- Different external edges cannot project to one edge. For a shared
endpoint use the triangle's third corner to obtain a four-cycle. -/
theorem TriangleFibers.unique (tri : TriangleFibers G π) (free : ¬HasDyadicCycle G)
    (x y x' y' : V) (e : G.Adj x y) (e' : G.Adj x' y')
    (sep : π x ≠ π y) (hx : π x = π x') (hy : π y = π y') :
    x = x' ∧ y = y' := by
  have aux (a b b' : V) (ab : G.Adj a b) (ab' : G.Adj a b')
      (hn : π a ≠ π b) (he : π b = π b') : b = b' := by
    by_contra h
    obtain ⟨_,z,hz,bz,zb'⟩ := tri b b' he h
    have : a = z := commonNeighbor_unique_of_no_dyadic free h ab.symm ab'.symm bz zb'.symm
    exact hn ((congrArg π this).trans hz)
  by_cases h : x = x'
  · subst x'
    exact ⟨rfl,aux _ _ _ e e' sep hy⟩
  by_cases h' : y = y'
  · subst y'
    exact (h (aux _ _ _ e.symm e'.symm sep.symm hx)).elim
  have ne : x ≠ y' := fun he => sep ((congrArg π he).trans hy.symm)
  have : y = x' := commonNeighbor_unique_of_no_dyadic free ne e (tri _ _ hy h').1.symm
    (tri _ _ hx h).1 e'.symm
  exact (sep (hx.trans (congrArg π this).symm)).elim

private theorem choose_ports [Nonempty V] (tri : TriangleFibers G π) (free : ¬HasDyadicCycle G) :
    ∃ p : W → W → V, (∀ b c, (G.map π).Adj b c → π (p b c) = b) ∧
      ∀ b c, (G.map π).Adj b c → G.Adj (p b c) (p c b) := by
  classical
  have one (b c : W) : ∃ t : V × V, (G.map π).Adj b c →
      G.Adj t.1 t.2 ∧ π t.1 = b ∧ π t.2 = c := by
    by_cases e : (G.map π).Adj b c
    · obtain ⟨x,y,h,hx,hy⟩ := ((SimpleGraph.map_adj' π G b c).mp e).2
      exact ⟨(x,y), fun _ => ⟨h,hx,hy⟩⟩
    · exact ⟨Classical.arbitrary _,fun h => (e h).elim⟩
  choose f hf using one
  refine ⟨fun b c => (f b c).1, fun b c h => (hf b c h).2.1, ?_⟩
  intro b c h
  obtain ⟨e,hb,hc⟩ := hf b c h
  obtain ⟨e',hc',hb'⟩ := hf c b h.symm
  have hn : π (f b c).1 ≠ π (f b c).2 := by rw [hb,hc]; exact h.ne
  have hh := tri.unique free _ _ _ _ e e'.symm hn (hb.trans hb'.symm) (hc.trans hc'.symm)
  rw [hh.2] at e
  exact e

private theorem turn_separation (h : separatedBranches G π)
    (p : W → W → V) (loc : ∀ b c, (G.map π).Adj b c → π (p b c) = b)
    (cross : ∀ b c, (G.map π).Adj b c → G.Adj (p b c) (p c b))
    (a b c d : W) (ab : (G.map π).Adj a b) (bc : (G.map π).Adj b c)
    (cd : (G.map π).Adj c d) (ac : a ≠ c) (bd : b ≠ d) :
    p b a ≠ p b c ∨ p c b ≠ p c d := by
  by_cases e : p b a = p b c
  · refine .inr fun e' => ?_
    have hb := loc b c bc
    have hc := loc c b bc.symm
    have ha := loc a b ab
    have hd := loc d c cd.symm
    apply h _ _ (cross b c bc) (by rw [hb, hc]; exact bc.ne)
    exact ⟨⟨p a b,p c b,e ▸ cross b a ab.symm,cross b c bc,
      by rw [hb,ha]; exact ab.ne.symm, by rw [hb,hc]; exact bc.ne, by rw [ha,hc]; exact ac⟩,
      ⟨p b c,p d c,cross c b bc.symm,e'.symm ▸ cross c d cd,
      by rw [hc,hb]; exact bc.ne.symm, by rw [hc,hd]; exact cd.ne, by rw [hb,hd]; exact bd⟩⟩
  · exact .inl e

/-- A dyadic cycle in the contracted graph forces a dyadic cycle in the
original. No minimum-order or degree assumption is needed for transfer. -/
theorem triangle_transfer [Nonempty V] (tri : TriangleFibers G π)
    (sep : separatedBranches G π) (h : HasDyadicCycle (G.map π)) : HasDyadicCycle G := by
  by_contra free
  obtain ⟨p,loc,cross⟩ := choose_ports tri free
  let E : DetourExpansion G (G.map π) := {
    proj := π
    port := p
    loc := loc
    cross := cross
    routes := fun a b c ab bc _ hn => by
      simpa only [loc b a ab.symm] using tri _ _ ((loc b a ab.symm).trans (loc b c bc).symm) hn
    separate := turn_separation sep p loc cross
  }
  exact free (E.dyadic h)

/-- No minimum failure of the deficit-one problem can have this proper
partition into triangles and singletons. The separation condition is on
individual vertices, including those of arbitrarily high degree. -/
theorem triangle_reduction [Fintype V] [Fintype W] [Nonempty V] [DecidableEq W]
    [DecidableRel G.Adj] (hb : OneDeficitBound (Fintype.card V)) (hd : degreeDeficit G ≤ 1)
    (hs : Function.Surjective π) (proper : ¬Function.Injective π)
    (size : ∀ w, (Finset.univ.filter fun x => π x = w).card ≤ 3)
    (tri : TriangleFibers G π) (sep : separatedBranches G π) : HasDyadicCycle G := by
  classical
  by_contra free
  let : Nonempty W := Nonempty.map π inferInstance
  have small := Fintype.card_lt_of_surjective_not_injective π hs proper
  have deficit := small_fiber_deficit hs size (tri.unique free)
  exact free (triangle_transfer tri sep (hb W (G.map π) small (deficit.trans hd)))

/-- If deleting r leaves a dyadic-free graph, a smaller comparison and
the local conditions force the missing path between two distinct neighbors
of r. The path is in the induced graph itself. -/
theorem triangle_terminal_path [Fintype V] [Fintype W] [Nonempty V] [DecidableEq W]
    [DecidableRel G.Adj] (hb : OneDeficitBound (Fintype.card V)) (hd : degreeDeficit G ≤ 1)
    (hs : Function.Surjective π) (proper : ¬Function.Injective π)
    (size : ∀ w, (Finset.univ.filter fun x => π x = w).card ≤ 3)
    (tri : TriangleFibers G π) (sep : separatedBranches G π)
    (r : V) (free : ¬ HasDyadicCycle (G.induce {v | v ≠ r})) :
    ∃ (k : ℕ) (x y : {v : V // v ≠ r}) (p : (G.induce {v | v ≠ r}).Walk x y),
      2 ≤ k ∧ G.Adj r x.val ∧ G.Adj r y.val ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k :=
  terminal_opening r (triangle_reduction hb hd hs proper size tri sep) free

end Erdos64
