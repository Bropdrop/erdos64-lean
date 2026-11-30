module

public import Mathlib.Combinatorics.SimpleGraph.CycleGraph

@[expose] public section

/-!
# Exact cycle expansion through a uniform subdivision

The hypotheses below describe actual paths: their endpoints, every edge, local
injectivity, separation from the branch vertices, and pairwise separation of
the interiors.  In particular, simplicity of the expanded cycle is a theorem,
not a premise.  No commutativity of edge transports is used.
-/

namespace Erdos64

universe u

/-- An injective cyclic enumeration of `n` vertices with all cyclic edges. -/
structure CycleSequence {V : Type u} (E : V → V → Prop) (n : Nat) where
  length_ge : 3 ≤ n
  vertex : Nat → V
  vertex_injective : ∀ {i j}, i < n → j < n → vertex i = vertex j → i = j
  adjacent : ∀ i, i < n → E (vertex i) (vertex ((i + 1) % n))

/-- A ring of equal-length, internally disjoint paths.  The half-open pieces
are proved disjoint below.  `m = 2` is permitted: this is useful when two
parallel contracted edges produce a genuine longer simple cycle. -/
structure UniformPathRing {V : Type u} (E : V → V → Prop) (m L : Nat) where
  length_pos : 0 < L
  branch : Nat → V
  branch_injective : ∀ {i k}, i < m → k < m → branch i = branch k → i = k
  path : Nat → Nat → V
  start : ∀ i, i < m → path i 0 = branch i
  finish : ∀ i, i < m → path i L = branch ((i + 1) % m)
  adjacent : ∀ i, i < m → ∀ j, j < L → E (path i j) (path i (j + 1))
  path_injective : ∀ i, i < m → ∀ {j k}, j ≤ L → k ≤ L →
    path i j = path i k → j = k
  interior_avoids_branch : ∀ i, i < m → ∀ j, 0 < j → j < L →
    ∀ k, k < m → path i j ≠ branch k
  interiors_disjoint : ∀ i, i < m → ∀ k, k < m → i ≠ k →
    ∀ j, 0 < j → j < L → ∀ t, 0 < t → t < L → path i j ≠ path k t

namespace UniformPathRing

variable {V : Type u} {E : V → V → Prop} {m L : Nat}

/-- Distinct half-open replacement paths never share a vertex, even at their
starts.  This is the key simplicity obligation in subdivision expansion. -/
theorem halfOpen_injective (R : UniformPathRing E m L)
    {i k j t : Nat} (hi : i < m) (hk : k < m) (hj : j < L) (ht : t < L)
    (h : R.path i j = R.path k t) : i = k ∧ j = t := by
  by_cases hj0 : j = 0
  · subst j
    by_cases ht0 : t = 0
    · subst t
      rw [R.start i hi, R.start k hk] at h
      exact ⟨R.branch_injective hi hk h, rfl⟩
    · have htpos : 0 < t := by omega
      have bad := R.interior_avoids_branch k hk t htpos ht i hi
      exact False.elim (bad (h.symm.trans (R.start i hi)))
  · have hjpos : 0 < j := by omega
    by_cases ht0 : t = 0
    · subst t
      exact False.elim (R.interior_avoids_branch i hi j hjpos hj k hk
        (h.trans (R.start k hk)))
    · have htpos : 0 < t := by omega
      by_cases hik : i = k
      · subst k
        exact ⟨rfl, R.path_injective i hi (Nat.le_of_lt hj) (Nat.le_of_lt ht) h⟩
      · exact False.elim (R.interiors_disjoint i hi k hk hik j hjpos hj t htpos ht h)

/-- Flatten the successive half-open paths in their cyclic order. -/
def expandedVertex (R : UniformPathRing E m L) (x : Nat) : V :=
  R.path (x / L) (x % L)

theorem expandedVertex_at (R : UniformPathRing E m L) (i j : Nat) (hj : j < L) :
    R.expandedVertex (i * L + j) = R.path i j := by
  unfold expandedVertex
  have hdiv : (i * L + j) / L = i := by
    rw [Nat.add_comm, Nat.add_mul_div_right _ _ R.length_pos,
      Nat.div_eq_of_lt hj, Nat.zero_add]
  rw [hdiv, Nat.mul_add_mod_self_right, Nat.mod_eq_of_lt hj]

theorem expandedVertex_injective (R : UniformPathRing E m L)
    {x y : Nat} (hx : x < m * L) (hy : y < m * L)
    (h : R.expandedVertex x = R.expandedVertex y) : x = y := by
  have hqx : x / L < m := (Nat.div_lt_iff_lt_mul R.length_pos).2 hx
  have hqy : y / L < m := (Nat.div_lt_iff_lt_mul R.length_pos).2 hy
  have heq := R.halfOpen_injective hqx hqy
    (Nat.mod_lt x R.length_pos) (Nat.mod_lt y R.length_pos) h
  have hxrep := Nat.div_add_mod' x L
  have hyrep := Nat.div_add_mod' y L
  rw [heq.1, heq.2] at hxrep
  exact hxrep.symm.trans hyrep

/-- Every edge survives expansion, including both sorts of junction and the
last-to-first edge. -/
theorem expandedVertex_adjacent (R : UniformPathRing E m L)
    (x : Nat) (hx : x < m * L) :
    E (R.expandedVertex x) (R.expandedVertex ((x + 1) % (m * L))) := by
  let q := x / L
  let r := x % L
  have hq : q < m := (Nat.div_lt_iff_lt_mul R.length_pos).2 hx
  have hr : r < L := Nat.mod_lt x R.length_pos
  have hrep : q * L + r = x := Nat.div_add_mod' x L
  have hleft : R.expandedVertex x = R.path q r := rfl
  rw [hleft]
  by_cases hinside : r + 1 < L
  · have hbound : (q + 1) * L ≤ m * L := Nat.mul_le_mul_right L (by omega)
    have hstep : x + 1 = q * L + (r + 1) := by omega
    have hlt : x + 1 < m * L := by
      rw [Nat.add_mul, Nat.one_mul] at hbound
      omega
    rw [Nat.mod_eq_of_lt hlt, hstep, R.expandedVertex_at q (r + 1) hinside]
    exact R.adjacent q hq r hr
  · have hend : r + 1 = L := by omega
    have hstep : x + 1 = (q + 1) * L := by
      rw [Nat.add_mul, Nat.one_mul]
      omega
    have hedge := R.adjacent q hq r hr
    rw [hend, R.finish q hq] at hedge
    by_cases hnext : q + 1 < m
    · have hlt : x + 1 < m * L := by
        rw [hstep]
        exact Nat.mul_lt_mul_of_pos_right hnext R.length_pos
      rw [Nat.mod_eq_of_lt hlt, hstep]
      have hz := R.expandedVertex_at (q + 1) 0 R.length_pos
      simp only [Nat.add_zero] at hz
      rw [hz, R.start (q + 1) hnext]
      simpa only [Nat.mod_eq_of_lt hnext] using hedge
    · have hlast : q + 1 = m := by omega
      have hm : 0 < m := Nat.lt_of_le_of_lt (Nat.zero_le q) hq
      rw [hstep, hlast, Nat.mod_self]
      have hz := R.expandedVertex_at 0 0 R.length_pos
      simp only [Nat.zero_mul, Nat.add_zero] at hz
      rw [hz, R.start 0 hm]
      simpa only [hlast, Nat.mod_self] using hedge

/-- A ring of `m` paths of length `L` is a simple cycle of exactly `m * L`
edges whenever that product is at least three. -/
def expand (R : UniformPathRing E m L) (hsize : 3 ≤ m * L) :
    CycleSequence E (m * L) where
  length_ge := hsize
  vertex := R.expandedVertex
  vertex_injective := R.expandedVertex_injective
  adjacent := R.expandedVertex_adjacent

end UniformPathRing

/-- Exact uniform expansion preserves powers of two. -/
theorem dyadic_mul {m L a b : Nat} (hm : m = 2 ^ a) (hL : L = 2 ^ b) :
    m * L = 2 ^ (a + b) := by
  rw [hm, hL, Nat.pow_add]

namespace CycleSequence

variable {V : Type u} {G : SimpleGraph V} {n : Nat}

/-- A simple cycle of length at least three never reuses an unoriented edge.
This is what permits different lifted copies of the same base edge to be
handled without assuming their base projections are different. -/
theorem edge_index_unique {E : V → V → Prop} (C : CycleSequence E n)
    {i k : Nat} (hi : i < n) (hk : k < n)
    (h : (C.vertex i = C.vertex k ∧
          C.vertex ((i + 1) % n) = C.vertex ((k + 1) % n)) ∨
         (C.vertex i = C.vertex ((k + 1) % n) ∧
          C.vertex ((i + 1) % n) = C.vertex k)) : i = k := by
  rcases h with h | h
  · exact C.vertex_injective hi hk h.1
  · have hn : 0 < n := Nat.lt_of_lt_of_le (by decide : 0 < 3) C.length_ge
    have h₁ := C.vertex_injective hi (Nat.mod_lt (k + 1) hn) h.1
    have h₂ := C.vertex_injective (Nat.mod_lt (i + 1) hn) hk h.2
    have hlen := C.length_ge
    by_cases hilast : i + 1 = n
    · rw [hilast, Nat.mod_self] at h₂
      have hk0 : k = 0 := h₂.symm
      subst k
      have h1n : 1 < n := by omega
      simp only [Nat.zero_add, Nat.mod_eq_of_lt h1n] at h₁
      omega
    · have hip : i + 1 < n := by omega
      rw [Nat.mod_eq_of_lt hip] at h₂
      by_cases hklast : k + 1 = n
      · rw [hklast, Nat.mod_self] at h₁
        omega
      · have hkp : k + 1 < n := by omega
        rw [Nat.mod_eq_of_lt hkp] at h₁
        omega

private theorem successor_of_sub_val_one {a b : Fin n}
    (h : (a - b).val = 1) : a.val = (b.val + 1) % n := by
  by_cases hle : b ≤ a
  · rw [Fin.sub_val_of_le hle] at h
    have hab : a.val = b.val + 1 := by omega
    rw [← hab, Nat.mod_eq_of_lt a.isLt]
  · have hlt : a < b := Nat.lt_of_not_ge hle
    rw [Fin.coe_sub_iff_lt.mpr hlt] at h
    have hb : b.val + 1 = n := by omega
    have ha : a.val = 0 := by omega
    rw [hb, Nat.mod_self, ha]

/-- A cyclic enumeration gives an injective graph homomorphism from the
ordinary cycle graph. -/
def toCopy (C : CycleSequence G.Adj n) : SimpleGraph.Copy (SimpleGraph.cycleGraph n) G where
  toHom := {
    toFun := fun i => C.vertex i.val
    map_rel' := by
      intro i j hij
      rcases SimpleGraph.cycleGraph_adj'.mp hij with h | h
      · have heq := successor_of_sub_val_one h
        have hadj := C.adjacent j.val j.isLt
        rw [← heq] at hadj
        exact hadj.symm
      · have heq := successor_of_sub_val_one h
        have hadj := C.adjacent i.val i.isLt
        rw [← heq] at hadj
        exact hadj
  }
  injective' := by
    intro i j h
    exact Fin.ext (C.vertex_injective i.isLt j.isLt h)

/-- The custom enumeration is connected to Mathlib's actual simple-cycle
predicate; the length is exactly the enumeration length. -/
theorem exists_isCycle (C : CycleSequence G.Adj n) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = n := by
  apply (SimpleGraph.cycleGraph_isContained_iff C.length_ge).mp
  exact ⟨C.toCopy⟩

/-- Enumerate a genuine Mathlib simple cycle by its ordered vertices. -/
def ofWalk {v : V} (p : G.Walk v v) (hp : p.IsCycle) : CycleSequence G.Adj p.length where
  length_ge := hp.three_le_length
  vertex := p.getVert
  vertex_injective := by
    intro i j hi hj hij
    exact hp.getVert_injOn' (by simp only [Set.mem_ofPred_eq]; omega)
      (by simp only [Set.mem_ofPred_eq]; omega) hij
  adjacent := by
    intro i hi
    have hadj := p.adj_getVert_succ hi
    by_cases hlast : i + 1 = p.length
    · simpa only [hlast, Nat.mod_self, SimpleGraph.Walk.getVert_zero,
        SimpleGraph.Walk.getVert_length] using hadj
    · have hlt : i + 1 < p.length := by omega
      simpa only [Nat.mod_eq_of_lt hlt] using hadj

end CycleSequence

namespace UniformPathRing

variable {V : Type u} {G : SimpleGraph V} {m L : Nat}

/-- Uniform subdivision expansion produces an actual Mathlib simple cycle,
with the exact multiplied length. -/
theorem exists_isCycle (R : UniformPathRing G.Adj m L) (hsize : 3 ≤ m * L) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = m * L :=
  (R.expand hsize).exists_isCycle

/-- Exact power-of-two cycle transfer, including the `4 * 2^a` and `8 * 2^a`
instances used for the four census bases. -/
theorem exists_dyadicCycle (R : UniformPathRing G.Adj m L) (hsize : 3 ≤ m * L)
    {a b : Nat} (hm : m = 2 ^ a) (hL : L = 2 ^ b) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = 2 ^ (a + b) := by
  obtain ⟨v, p, hp, hlen⟩ := R.exists_isCycle hsize
  exact ⟨v, p, hp, hlen.trans (dyadic_mul hm hL)⟩

end UniformPathRing

end Erdos64
