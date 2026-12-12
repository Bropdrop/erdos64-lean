module

public import Erdos64.PathFan

/-!
# Endpoint turns of complementary path families

Record the neighbor after the start and the neighbor before the end.
When both families use at least two such ordered pairs, the first or last
edge is common to all paths, or the two sets are exactly the opposite
diagonals of a two-by-two rectangle. In the latter case the two paths from
the shorter family can be chosen internally disjoint, making a cycle of
twice their common length.
-/

@[expose] public section

namespace Erdos64

variable {V : Type*} {G : SimpleGraph V} {a b : V} {k g s t : ℕ}

/-- All first and last neighbors realized by simple paths with fixed
endpoints and fixed length. Multiplicity of a turn is irrelevant here. -/
def endpointTurns (G : SimpleGraph V) (a b : V) (s : ℕ) : Set (V × V) :=
  {z | ∃ p : G.Walk a b, p.IsPath ∧ p.length = s ∧ (p.snd,p.penultimate) = z}

/-- The same first edge or the same last edge for both families together. -/
def SharedTurnCoordinate (A B : Set (V × V)) : Prop :=
  (∃ x, ∀ z ∈ A ∪ B, z.1 = x) ∨ (∃ y, ∀ z ∈ A ∪ B, z.2 = y)

/-- The two sets share neither a common row nor a common column and
consist of complementary diagonals in the indicated rectangle. -/
def OppositeTurns (A B : Set (V × V)) : Prop :=
  ∃ x y z w, x ≠ y ∧ z ≠ w ∧ A = {(x,z),(y,w)} ∧ B = {(x,w),(y,z)}

namespace EndpointTurns

private theorem exact_pair {I : Type*} {S : Set I} {x y : I} (hS : S.Nontrivial)
    (hs : ∀ z ∈ S, z = x ∨ z = y) : S = {x,y} := by
  obtain ⟨u,hu,v,hv,hne⟩ := hS
  ext z
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
  refine ⟨hs z, ?_⟩
  have := hs u hu
  have := hs v hv
  grind

private theorem row {A B : Set (V × V)}
    (h : ∀ p ∈ A, ∀ q ∈ B, p.1 = q.1 ∨ p.2 = q.2)
    {p q : V × V} (hp : p ∈ A) (hq : q ∈ A)
    (he : p.1 = q.1) (hne : p ≠ q) :
    ∀ r ∈ B, r.1 = p.1 := by
  intro r hr
  have h₂ : p.2 ≠ q.2 := fun e => hne (Prod.ext he e)
  have hrp := h p hp r hr
  have hrq := h q hq r hr
  grind

private theorem column {A B : Set (V × V)}
    (h : ∀ p ∈ A, ∀ q ∈ B, p.1 = q.1 ∨ p.2 = q.2)
    {p q : V × V} (hp : p ∈ A) (hq : q ∈ A)
    (he : p.2 = q.2) (hne : p ≠ q) :
    ∀ r ∈ B, r.2 = p.2 := by
  intro r hr
  have h₁ : p.1 ≠ q.1 := fun e => hne (Prod.ext e he)
  have hrp := h p hp r hr
  have hrq := h q hq r hr
  grind

private theorem diagonals {A B : Set (V × V)}
    (h : ∀ p ∈ A, ∀ q ∈ B, p.1 = q.1 ∨ p.2 = q.2)
    {x y z w : V} (hp : (x,z) ∈ A) (hq : (y,w) ∈ A)
    (h₁ : x ≠ y) (h₂ : z ≠ w) (hB : B.Nontrivial) :
    B = {(x,w),(y,z)} := by
  apply exact_pair hB
  rintro ⟨r,t⟩ hr
  have hpr : x = r ∨ z = t := h _ hp _ hr
  have hqr : y = r ∨ w = t := h _ hq _ hr
  simp only [Prod.mk.injEq]
  grind

/-- The purely combinatorial step. Each pair in the first set agrees
in at least one coordinate with *every* pair in the second set. -/
theorem classify {A B : Set (V × V)}
    (hA : A.Nontrivial) (hB : B.Nontrivial)
    (h : ∀ p ∈ A, ∀ q ∈ B, p.1 = q.1 ∨ p.2 = q.2) :
    SharedTurnCoordinate A B ∨ OppositeTurns A B := by
  have h' : ∀ p ∈ B, ∀ q ∈ A, p.1 = q.1 ∨ p.2 = q.2 := by
    intro p hp q hq
    exact (h q hq p hp).imp Eq.symm Eq.symm
  obtain ⟨⟨x,z⟩,hp,⟨y,w⟩,hq,hne⟩ := hA
  by_cases h₁ : x = y
  · have hrow := row h hp hq h₁ hne
    obtain ⟨u,hu,v,hv,huv⟩ := hB
    have ha := row h' hu hv ((hrow u hu).trans (hrow v hv).symm) huv
    refine .inl (.inl ⟨x, ?_⟩)
    rintro r (hr|hr)
    · exact (ha r hr).trans (hrow u hu)
    · exact hrow r hr
  by_cases h₂ : z = w
  · have hcol := column h hp hq h₂ hne
    obtain ⟨u,hu,v,hv,huv⟩ := hB
    have ha := column h' hu hv ((hcol u hu).trans (hcol v hv).symm) huv
    refine .inl (.inr ⟨z, ?_⟩)
    rintro r (hr|hr)
    · exact (ha r hr).trans (hcol u hu)
    · exact hcol r hr
  have hb := diagonals h hp hq h₁ h₂ hB
  have hu : (x,w) ∈ B := by rw [hb]; simp
  have hv : (y,z) ∈ B := by rw [hb]; simp
  exact .inr ⟨x,y,z,w,h₁,h₂,diagonals h' hu hv h₁ (Ne.symm h₂) ⟨_,hp,_,hq,hne⟩,hb⟩

end EndpointTurns

/-- Exact alternatives for two nontrivial sets of endpoint turns at
complementary lengths. The two path lengths need not agree. -/
theorem complementary_turns (hf : ¬ HasDyadicCycle G)
    (hg : ∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length)
    (hab : a ≠ b) (hk : 2 ≤ k) (hs : s+t = 2^k) (hle : 2^k ≤ 2*g)
    (hA : (endpointTurns G a b s).Nontrivial) (hB : (endpointTurns G a b t).Nontrivial) :
    SharedTurnCoordinate (endpointTurns G a b s) (endpointTurns G a b t) ∨
      OppositeTurns (endpointTurns G a b s) (endpointTurns G a b t) := by
  apply EndpointTurns.classify hA hB
  rintro _ ⟨p,hp,hp',rfl⟩ _ ⟨q,hq,hq',rfl⟩
  exact path_snd_or_penultimate_of_le hf hg hab hp hq hk (by rw [hp',hq',hs]) hle

/-- Three different turns on the first side and two on the second force
one common first edge or one common last edge across both families. -/
theorem complementary_turns_of_three (hf : ¬ HasDyadicCycle G)
    (hg : ∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length)
    (hab : a ≠ b) (hk : 2 ≤ k) (hs : s+t = 2^k) (hle : 2^k ≤ 2*g)
    (hA : 3 ≤ (endpointTurns G a b s).ncard) (hB : (endpointTurns G a b t).Nontrivial) :
    SharedTurnCoordinate (endpointTurns G a b s) (endpointTurns G a b t) := by
  have ha : (endpointTurns G a b s).Nontrivial :=
    (Set.one_lt_ncard_iff_nontrivial_and_finite.mp (show 1 < (endpointTurns G a b s).ncard by omega)).1
  rcases complementary_turns hf hg hab hk hs hle ha hB with h | ⟨x,y,z,w,hxy,_,he,_⟩
  · exact h
  rw [he, Set.ncard_pair (show (x,z) ≠ (y,w) from fun h => hxy (congrArg Prod.fst h))] at hA
  omega

/-- The opposite-diagonals case also forces a specific cycle. Two paths
realizing different first and last edges in the shorter family have no
common interior by the two-girths bound. -/
theorem OppositeTurns.short_cycle {B : Set (V × V)}
    (h : OppositeTurns (endpointTurns G a b s) B)
    (hg : ∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length)
    (hshort : s < g) :
    ∃ c : G.Walk a a, c.IsCycle ∧ c.length = 2*s := by
  obtain ⟨x,y,z,w,hxy,hzw,he,_⟩ := h
  have hx : (x,z) ∈ endpointTurns G a b s := by rw [he]; simp
  have hy : (y,w) ∈ endpointTurns G a b s := by rw [he]; simp
  obtain ⟨p,hp,hlp,ep⟩ := hx
  obtain ⟨rfl,rfl⟩ := Prod.mk.inj ep
  obtain ⟨q,hq,hlq,eq⟩ := hy
  obtain ⟨rfl,rfl⟩ := Prod.mk.inj eq
  have hlen : 3 ≤ p.length + q.length := by
    by_contra hbad
    exact hxy ((p.getVert_of_length_le (show p.length ≤ 1 by omega)).trans
      (q.getVert_of_length_le (show q.length ≤ 1 by omega)).symm)
  refine ⟨p.append q.reverse, isCycle_of_disjoint_paths hp hq hlen ?_,?_⟩
  · rintro ⟨r,hra,hrb,hrp,hrq⟩
    have := two_girths_of_intersection hg hp hq hxy hzw hra hrb hrp hrq
    omega
  · rw [SimpleGraph.Walk.length_append, SimpleGraph.Walk.length_reverse,hlp,hlq,two_mul]

/-- In particular, excluding cycles through the starting endpoint of
twice the shorter length rules out the only exception. -/
theorem complementary_turns_of_no_double (hf : ¬ HasDyadicCycle G)
    (hg : ∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length)
    (hab : a ≠ b) (hk : 2 ≤ k) (hs : s+t = 2^k) (hle : 2^k ≤ 2*g) (hlt : s < t)
    (hA : (endpointTurns G a b s).Nontrivial) (hB : (endpointTurns G a b t).Nontrivial)
    (hno : ∀ c : G.Walk a a, c.IsCycle → c.length ≠ 2*s) :
    SharedTurnCoordinate (endpointTurns G a b s) (endpointTurns G a b t) := by
  rcases complementary_turns hf hg hab hk hs hle hA hB with h | h
  · exact h
  obtain ⟨c,hc,hl⟩ := h.short_cycle hg (by omega)
  exact (hno c hc hl).elim

end Erdos64
