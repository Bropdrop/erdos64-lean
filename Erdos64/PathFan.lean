module

public import Erdos64.PathIntersection

/-!
# Shared first or last edges under a girth bound

At an interior intersection, prefixes with different initial edges contain
a cycle. The reversed suffixes do as well if the last edges differ. Their
length budgets sum to the total length of the two paths. This controls
complementary lengths even when the two lengths are unequal.
-/

@[expose] public section

namespace Erdos64

variable {V : Type*} {G : SimpleGraph V} {a b : V} {k g : ℕ} {p q : G.Walk a b}

private theorem prefix_lengths [DecidableEq V] (hp : p.IsPath)
    {x : V} (hx : x ∈ p.support) (hy : x ∈ p.reverse.support) :
    (p.takeUntil x hx).length + (p.reverse.takeUntil x hy).length = p.length := by
  have h := SimpleGraph.Walk.getVert_length_takeUntil hy
  rw [p.getVert_reverse] at h
  have he : (p.takeUntil x hx).length = p.length - (p.reverse.takeUntil x hy).length :=
    hp.getVert_injOn (p.length_takeUntil_le_length hx) (Nat.sub_le _ _)
      ((SimpleGraph.Walk.getVert_length_takeUntil hx).trans h.symm)
  have hl := p.reverse.length_takeUntil_le_length hy
  rw [p.length_reverse] at hl
  omega

private theorem prefix_bound [DecidableEq V]
    (hg : ∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length)
    (hp : p.IsPath) (hq : q.IsPath) (hne : p.snd ≠ q.snd)
    {x : V} (hxa : x ≠ a) (hx : x ∈ p.support) (hy : x ∈ q.support) :
    g ≤ (p.takeUntil x hx).length + (q.takeUntil x hy).length := by
  have he : p.takeUntil x hx ≠ q.takeUntil x hy := by
    intro e
    apply hne
    rw [← SimpleGraph.Walk.snd_takeUntil hxa p hx, e, SimpleGraph.Walk.snd_takeUntil hxa q hy]
  obtain ⟨w,-,-,c,hc,hl⟩ :=
    (hp.takeUntil hx).exists_isCycle_length_le_add_of_ne (hq.takeUntil hy) he
  exact (hg w c hc).trans hl

/-- Different initial edges and different final edges consume at least
two girths whenever two simple paths meet internally. -/
theorem two_girths_of_intersection
    (hg : ∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length)
    (hp : p.IsPath) (hq : q.IsPath)
    (hfirst : p.snd ≠ q.snd) (hlast : p.penultimate ≠ q.penultimate)
    {x : V} (hxa : x ≠ a) (hxb : x ≠ b) (hx : x ∈ p.support) (hy : x ∈ q.support) :
    2*g ≤ p.length + q.length := by
  classical
  have hx' : x ∈ p.reverse.support := by simpa using hx
  have hy' : x ∈ q.reverse.support := by simpa using hy
  have hf := prefix_bound hg hp hq hfirst hxa hx hy
  have hl := prefix_bound hg hp.reverse hq.reverse (by simpa using hlast) hxb hx' hy'
  have hpl := prefix_lengths hp hx hx'
  have hql := prefix_lengths hq hy hy'
  omega

/-- Paths of complementary lengths with dyadic sum below twice the girth
must have a common first edge or a common last edge. -/
theorem path_snd_or_penultimate (hf : ¬ HasDyadicCycle G)
    (hg : ∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length) (hab : a ≠ b)
    (hp : p.IsPath) (hq : q.IsPath) (hk : 2 ≤ k)
    (hs : p.length + q.length = 2^k) (hlt : 2^k < 2*g) :
    p.snd = q.snd ∨ p.penultimate = q.penultimate := by
  obtain ⟨x,hxa,hxb,hx,hy⟩ := path_conflict hf hab hp hq hk hs
  by_cases hfirst : p.snd = q.snd
  · exact .inl hfirst
  right
  by_contra hlast
  have := two_girths_of_intersection hg hp hq hfirst hlast hxa hxb hx hy
  omega

/-- At equality the girth lower bound itself is a power of two and
hence cannot occur as a cycle length. -/
theorem path_snd_or_penultimate_of_le (hf : ¬ HasDyadicCycle G)
    (hg : ∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length) (hab : a ≠ b)
    (hp : p.IsPath) (hq : q.IsPath) (hk : 2 ≤ k)
    (hs : p.length + q.length = 2^k) (hle : 2^k ≤ 2*g) :
    p.snd = q.snd ∨ p.penultimate = q.penultimate := by
  rcases hle.lt_or_eq with hlt | he
  · exact path_snd_or_penultimate hf hg hab hp hq hk hs hlt
  have hg' (v : V) (c : G.Walk v v) (hc : c.IsCycle) : g+1 ≤ c.length := by
    have hgc := hg _ _ hc
    by_contra h
    have hlen := hc.three_le_length
    obtain ⟨j,rfl⟩ : ∃ j, k = j+1 := ⟨k-1,by omega⟩
    rw [pow_succ] at he
    have hj : 2 ≤ j := by
      by_contra hj'
      have hj1 : j = 1 := by omega
      rw [hj1, pow_one] at he
      omega
    exact hf ⟨j,v,c,hj,hc,by omega⟩
  exact path_snd_or_penultimate hf hg' hab hp hq hk hs (by omega)

/-- A family of ordered pairs agreeing pairwise in at least one
coordinate is constant in one coordinate. This includes the empty family. -/
private theorem one_coordinate {I : Type*} (s : I → Prop) (u v : I → V)
    (h : ∀ p q, s p → s q → u p = u q ∨ v p = v q) :
    (∀ p q, s p → s q → u p = u q) ∨ (∀ p q, s p → s q → v p = v q) := by
  by_cases hu : ∀ p q, s p → s q → u p = u q
  · exact .inl hu
  push Not at hu
  obtain ⟨p,q,hp,hq,hne⟩ := hu
  have hpq := (h p q hp hq).resolve_left hne
  have fixed (r : I) (hr : s r) : v r = v p := by
    rcases h r p hr hp with h₁ | h₁
    · rcases h r q hr hq with h₂ | h₂
      · exact (hne (h₁.symm.trans h₂)).elim
      · exact h₂.trans hpq.symm
    · exact h₁
  exact .inr fun r t hr ht => (fixed r hr).trans (fixed t ht).symm

/-- The quantifier is simultaneous over the entire family of simple
paths of this length, including when the family is empty. -/
theorem dyadic_path_fan_pairwise (hf : ¬ HasDyadicCycle G)
    (hg : ∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length)
    (hab : a ≠ b) (hk : 1 ≤ k) (hle : 2^k ≤ g) :
    (∀ p q : G.Walk a b, p.IsPath ∧ p.length = 2^k → q.IsPath ∧ q.length = 2^k →
      p.snd = q.snd) ∨
    (∀ p q : G.Walk a b, p.IsPath ∧ p.length = 2^k → q.IsPath ∧ q.length = 2^k →
      p.penultimate = q.penultimate) := by
  apply one_coordinate (fun p : G.Walk a b => p.IsPath ∧ p.length = 2^k)
    SimpleGraph.Walk.snd SimpleGraph.Walk.penultimate
  rintro p q ⟨hp,hlp⟩ ⟨hq,hlq⟩
  apply path_snd_or_penultimate_of_le hf hg hab hp hq (k := k+1) (by omega)
  · rw [hlp,hlq,pow_succ,Nat.mul_two]
  · rw [pow_succ]
    omega

/-- At a power-of-two length below the girth, every nonempty family
of simple paths with the same distinct endpoints shares a first edge
or shares a last edge. -/
theorem dyadic_path_fan (hf : ¬ HasDyadicCycle G)
    (hg : ∀ (v : V) (c : G.Walk v v), c.IsCycle → g ≤ c.length)
    (hab : a ≠ b) (hk : 1 ≤ k) (hlt : 2^k < g)
    (hne : ∃ p : G.Walk a b, p.IsPath ∧ p.length = 2^k) :
    (∃ x, G.Adj a x ∧ ∀ p : G.Walk a b, p.IsPath → p.length = 2^k → p.snd = x) ∨
    (∃ y, G.Adj b y ∧ ∀ p : G.Walk a b, p.IsPath → p.length = 2^k → p.penultimate = y) := by
  obtain ⟨q,hq⟩ := hne
  have hn : ¬q.Nil := SimpleGraph.Walk.not_nil_of_ne hab
  rcases dyadic_path_fan_pairwise hf hg hab hk hlt.le with h | h
  · exact .inl ⟨q.snd, SimpleGraph.Walk.adj_snd hn, fun p hp hl => h p q ⟨hp,hl⟩ hq⟩
  · exact .inr ⟨q.penultimate, (SimpleGraph.Walk.adj_penultimate hn).symm,
      fun p hp hl => h p q ⟨hp,hl⟩ hq⟩

end Erdos64
