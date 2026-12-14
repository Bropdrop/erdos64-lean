module

public import Erdos64.TerminalPacking
import Mathlib.Data.Set.Card.Arithmetic
public import Mathlib.Combinatorics.SimpleGraph.Metric

/-!
# Lifting paths across disjoint branch sets

A traversal of a chain uses one link between successive sets and
a shortest internal route in each chosen connected subgraph.
The same splicing argument lifts whole packings in a minor model.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph

variable {V W : Type*} {G : SimpleGraph V} {H : SimpleGraph W}

private theorem branch_distance {B : Set V} {K : SimpleGraph B}
    (sub : K ≤ G.induce B) (conn : K.Connected) (a b : B) :
    ∃ p : G.Walk a.val b.val, p.IsPath ∧ p.length = K.dist a b ∧
      ∀ v ∈ p.support, v ∈ B := by
  obtain ⟨p, hp, len⟩ := conn.exists_path_of_dist a b
  let f := (Embedding.induce (G := G) B).toHom.comp (Hom.ofLE sub)
  have inj : Function.Injective f := Subtype.val_injective
  refine ⟨p.map f, hp.map inj, (Walk.length_map f p).trans len, ?_⟩
  intro v hv
  change v ∈ (p.map f).support at hv
  rw [Walk.support_map, List.mem_map] at hv
  obtain ⟨u, _, rfl⟩ := hv
  exact u.property

private theorem link_step {a b c d : V} {p : G.Walk a b} {q : G.Walk c d}
    (single : p.IsPath) (rest : q.IsPath)
    (apart : List.Disjoint p.support q.support) (edge : G.Adj b c) :
    ∃ w : G.Walk a d, w.IsPath ∧ w.length = p.length + q.length + 1 ∧
      (∀ v, v ∈ w.support ↔ v ∈ p.support ∨ v ∈ q.support) ∧
      s(b, c) ∈ w.edges ∧ ∀ e ∈ q.edges, e ∈ w.edges := by
  refine ⟨p.append (.cons edge q), ?_, ?_, ?_⟩
  · refine (Walk.isPath_append _ _).mpr ⟨single, ?_, ?_⟩
    · exact (rest.cons (h := edge) (fun hb => apart p.end_mem_support hb)).tail
    · rw [Walk.support_cons, List.tail_cons]
      exact apart
  · rw [Walk.length_append, Walk.length_cons, Nat.add_assoc]
  · refine ⟨?_, ?_⟩
    · intro v
      rw [Walk.support_append, Walk.support_cons, List.tail_cons, List.mem_append]
    · rw [Walk.edges_append, Walk.edges_cons]
      exact ⟨List.mem_append_right _ List.mem_cons_self,
        fun e h => List.mem_append_right _ (List.mem_cons_of_mem _ h)⟩

/-- For specified entry and exit points, use each actual link and
charge its single edge plus the exact internal distances. -/
theorem link_chain_dist {n : ℕ} (B : Fin (n + 1) → Set V)
    (K : ∀ i, SimpleGraph (B i))
    (sub : ∀ i, K i ≤ G.induce (B i)) (conn : ∀ i, (K i).Connected)
    (sep : ∀ i j, i ≠ j → Disjoint (B i) (B j))
    (a b : ∀ i, B i)
    (links : ∀ i : Fin n, G.Adj (b i.castSucc).val (a i.succ).val) :
    ∃ p : G.Walk (a 0).val (b (Fin.last n)).val, p.IsPath ∧
      p.length = n + ∑ i, (K i).dist (a i) (b i) ∧
      (∀ i, (a i).val ∈ p.support ∧ (b i).val ∈ p.support) ∧
      (∀ v ∈ p.support, ∃ i, v ∈ B i) ∧
      ∀ i : Fin n, s((b i.castSucc).val, (a i.succ).val) ∈ p.edges := by
  induction n with
  | zero =>
    obtain ⟨p, path, len, inside⟩ := branch_distance (sub 0) (conn 0) (a 0) (b 0)
    refine ⟨p, path, ?_, ?_, fun v hv => ⟨0, inside v hv⟩, fun i => Fin.elim0 i⟩
    · simpa using len
    · intro i
      have hi : i = 0 := by omega
      rw [hi]
      exact ⟨p.start_mem_support, p.end_mem_support⟩
  | succ n ih =>
    obtain ⟨p, path, len, inside⟩ := branch_distance (sub 0) (conn 0) (a 0) (b 0)
    obtain ⟨q, tail, cost, hits, within, used⟩ := ih (fun i => B i.succ) (fun i => K i.succ)
      (fun i => sub i.succ) (fun i => conn i.succ)
      (fun i j h => sep i.succ j.succ (by simpa using h))
      (fun i => a i.succ) (fun i => b i.succ) (fun i => links i.succ)
    have apart : List.Disjoint p.support q.support := by
      intro v vp vq
      obtain ⟨i, hi⟩ := within v vq
      exact Set.disjoint_left.mp (sep 0 i.succ (Fin.succ_ne_zero _).symm) (inside v vp) hi
    obtain ⟨w, good, dist, support, first, more⟩ := link_step path tail apart (links 0)
    refine ⟨w, good, ?_, ?_, ?_, ?_⟩
    · rw [Fin.sum_univ_succ, dist, len, cost]
      omega
    · intro i
      refine Fin.cases ?_ (fun j => ?_) i
      · exact ⟨(support _).mpr (.inl p.start_mem_support),
          (support _).mpr (.inl p.end_mem_support)⟩
      · exact ⟨(support _).mpr (.inr (hits j).1), (support _).mpr (.inr (hits j).2)⟩
    · intro v hv
      rcases (support _).mp hv with vp | vq
      · exact ⟨0, inside v vp⟩
      obtain ⟨i, vi⟩ := within v vq
      exact ⟨i.succ, vi⟩
    · intro i
      exact Fin.cases first (fun j => more _ (used j)) i

/-- A link need only exist. The outer ends may be prescribed even
when there is just one branch set, or an internal visit is a singleton. -/
theorem link_chain_path {n : ℕ} (B : Fin (n + 1) → Set V)
    (conn : ∀ i, (G.induce (B i)).Connected)
    (sep : ∀ i j, i ≠ j → Disjoint (B i) (B j))
    (links : ∀ i : Fin n, ∃ u : B i.castSucc, ∃ v : B i.succ, G.Adj u.val v.val)
    (x : B 0) (y : B (Fin.last n)) :
    ∃ p : G.Walk x.val y.val, p.IsPath ∧ n ≤ p.length ∧
      (∀ i, ∃ v ∈ p.support, v ∈ B i) ∧
      ∀ v ∈ p.support, ∃ i, v ∈ B i := by
  choose u v edge using links
  let a : ∀ i, B i := Fin.cases (motive := fun i => B i) x v
  let b : ∀ i, B i := Fin.lastCases (motive := fun i => B i) y u
  have actual (i : Fin n) : G.Adj (b i.castSucc).val (a i.succ).val := by
    simp only [a, b, Fin.cases_succ, Fin.lastCases_castSucc]
    exact edge i
  have ha : a 0 = x := Fin.cases_zero
  have hb : b (Fin.last n) = y := Fin.lastCases_last
  rw [← ha, ← hb]
  obtain ⟨p, hp, len, hit, stay, _⟩ :=
    link_chain_dist B (fun i => G.induce (B i)) (fun _ => le_rfl) conn sep a b actual
  exact ⟨p, hp, len ▸ Nat.le_add_right _ _, fun i =>
    ⟨(a i).val, (hit i).1, (a i).property⟩, stay⟩

private theorem packing_card {m : ℕ} {x y : Fin m → V}
    (p : ∀ i, G.Walk (x i) (y i)) (hp : ∀ i, (p i).IsPath)
    (apart : ∀ i j, i ≠ j → List.Disjoint (p i).support (p j).support) :
    {v | ∃ i, v ∈ (p i).support}.ncard = ∑ i, ((p i).length + 1) := by
  classical
  let S := fun i => {v | v ∈ (p i).support}
  have eq : {v | ∃ i, v ∈ (p i).support} = ⋃ i, S i := by
    ext v
    simp only [S, Set.mem_ofPred_eq, Set.mem_iUnion]
  have finite (i) : (S i).Finite := (p i).support.finite_toSet
  have pair : Pairwise (fun i j => Disjoint (S i) (S j)) := by
    intro i j ij
    exact Set.disjoint_left.mpr (fun _ h => apart i j ij h)
  rw [eq, Set.ncard_iUnion_of_finite finite pair, finsum_eq_sum_of_fintype]
  refine Finset.sum_congr rfl ?_
  intro i _
  have members : S i = ↑(p i).support.toFinset := by
    ext v
    simp only [S, Set.mem_ofPred_eq, Finset.mem_coe, List.mem_toFinset]
  rw [members, Set.ncard_coe_finset, List.toFinset_card_of_nodup (hp i).support_nodup,
    Walk.length_support]

/-- Simultaneously visit a family of disjoint chains. The number of
links can vary from chain to chain and can be zero. -/
theorem link_chain_packing {m : ℕ} (n : Fin m → ℕ)
    (B : ∀ i, Fin (n i + 1) → Set V)
    (conn : ∀ i j, (G.induce (B i j)).Connected)
    (sep : ∀ i j k, j ≠ k → Disjoint (B i j) (B i k))
    (cross : ∀ i l, i ≠ l → ∀ j k, Disjoint (B i j) (B l k))
    (links : ∀ i, ∀ j : Fin (n i), ∃ u : B i j.castSucc, ∃ v : B i j.succ,
      G.Adj u.val v.val) :
    ∃ (x y : Fin m → V) (p : ∀ i, G.Walk (x i) (y i)),
      (∀ i, (p i).IsPath) ∧
      (∀ i l, i ≠ l → List.Disjoint (p i).support (p l).support) ∧
      (∀ i j, ∃ v ∈ (p i).support, v ∈ B i j) ∧
      (∀ i, ∀ v ∈ (p i).support, ∃ j, v ∈ B i j) ∧
      (∑ i, (n i + 1)) ≤ {v | ∃ i, v ∈ (p i).support}.ncard := by
  let pick := fun i j => Classical.choice (conn i j).nonempty
  choose p hp len hits stay using fun i =>
    link_chain_path (B i) (conn i) (sep i) (links i) (pick i 0) (pick i (Fin.last (n i)))
  have apart : ∀ i l, i ≠ l → List.Disjoint (p i).support (p l).support := by
    intro i l ne v hi hl
    obtain ⟨j, vj⟩ := stay i v hi
    obtain ⟨k, vk⟩ := stay l v hl
    exact Set.disjoint_left.mp (cross i l ne j k) vj vk
  refine ⟨_, _, p, hp, apart, hits, stay, ?_⟩
  rw [packing_card p hp apart]
  exact Finset.sum_le_sum (fun i _ => Nat.succ_le_succ (len i))

/-- The total number of disjoint branch sets in linked chains is
bounded by the coverage of the same number of disjoint paths. -/
theorem link_chain_capacity {m k b : ℕ} (bound : pathCapacity G k b) (few : m ≤ k)
    (n : Fin m → ℕ) (B : ∀ i, Fin (n i + 1) → Set V)
    (conn : ∀ i j, (G.induce (B i j)).Connected)
    (sep : ∀ i j l, j ≠ l → Disjoint (B i j) (B i l))
    (cross : ∀ i l, i ≠ l → ∀ j q, Disjoint (B i j) (B l q))
    (links : ∀ i, ∀ j : Fin (n i), ∃ u : B i j.castSucc, ∃ v : B i j.succ,
      G.Adj u.val v.val) :
    (∑ i, (n i + 1)) ≤ b := by
  obtain ⟨x, y, p, hp, apart, _, _, covered⟩ :=
    link_chain_packing n B conn sep cross links
  exact covered.trans (bound m few x y p hp apart)

/-- In a branch-set model, lift a simple path with prescribed outer
ends. The lifted path meets exactly the represented sets and stays in
their union. Its length cannot decrease. -/
theorem link_minor_path (B : W → Set V) (conn : ∀ i, (G.induce (B i)).Connected)
    (sep : ∀ i j, i ≠ j → Disjoint (B i) (B j))
    (links : ∀ ⦃i j⦄, H.Adj i j → ∃ u : B i, ∃ v : B j, G.Adj u.val v.val)
    {x y : W} (p : H.Walk x y) (simple : p.IsPath) (a : B x) (b : B y) :
    ∃ q : G.Walk a.val b.val, q.IsPath ∧ p.length ≤ q.length ∧
      (∀ i ∈ p.support, ∃ v ∈ q.support, v ∈ B i) ∧
      ∀ v ∈ q.support, ∃ i ∈ p.support, v ∈ B i := by
  induction p with
  | @nil i =>
    obtain ⟨q, hp, _, stay⟩ := branch_distance (G := G) le_rfl (conn i) a b
    refine ⟨q, hp, Nat.zero_le _, ?_, fun v h => ⟨i, by simp, stay v h⟩⟩
    intro j hj
    have e : j = i := by simpa using hj
    subst j
    exact ⟨a.val, q.start_mem_support, a.property⟩
  | @cons i j k e p ih =>
    obtain ⟨u, v, edge⟩ := links e
    obtain ⟨r, hr, _, inside⟩ := branch_distance (G := G) le_rfl (conn i) a u
    obtain ⟨s, hs, cost, hits, stay⟩ := ih simple.of_cons v b
    have no : i ∉ p.support := by
      have nd := simple.support_nodup
      rw [Walk.support_cons, List.nodup_cons] at nd
      exact nd.1
    have apart : List.Disjoint r.support s.support := by
      intro z zr zs
      obtain ⟨l, lp, zl⟩ := stay z zs
      exact Set.disjoint_left.mp (sep i l (by rintro rfl; contradiction)) (inside z zr) zl
    obtain ⟨q, path, len, visit, _, _⟩ := link_step hr hs apart edge
    refine ⟨q, path, ?_, ?_, ?_⟩
    · rw [len, Walk.length_cons]
      omega
    · intro l hl
      rw [Walk.support_cons, List.mem_cons] at hl
      rcases hl with rfl | lp
      · exact ⟨a.val, (visit _).mpr (.inl r.start_mem_support), a.property⟩
      obtain ⟨z, zs, zl⟩ := hits l lp
      exact ⟨z, (visit _).mpr (.inr zs), zl⟩
    · intro z hz
      rw [Walk.support_cons]
      rcases (visit z).mp hz with zr | zs
      · exact ⟨i, List.mem_cons_self, inside z zr⟩
      obtain ⟨l, lp, zl⟩ := stay z zs
      exact ⟨l, List.mem_cons_of_mem _ lp, zl⟩

/-- Lift a packing of simple paths in a minor. The packing in the
original graph has the same number of paths and covers at least
as many vertices. No finiteness of either ambient graph is needed. -/
theorem link_minor_packing (B : W → Set V) (conn : ∀ i, (G.induce (B i)).Connected)
    (sep : ∀ i j, i ≠ j → Disjoint (B i) (B j))
    (links : ∀ ⦃i j⦄, H.Adj i j → ∃ u : B i, ∃ v : B j, G.Adj u.val v.val)
    {m : ℕ} {x y : Fin m → W} (p : ∀ i, H.Walk (x i) (y i))
    (hp : ∀ i, (p i).IsPath)
    (apart : ∀ i j, i ≠ j → List.Disjoint (p i).support (p j).support)
    (a : ∀ i, B (x i)) (b : ∀ i, B (y i)) :
    ∃ q : ∀ i, G.Walk (a i).val (b i).val,
      (∀ i, (q i).IsPath) ∧
      (∀ i j, i ≠ j → List.Disjoint (q i).support (q j).support) ∧
      (∀ i, (p i).length ≤ (q i).length) ∧
      (∀ i, ∀ j ∈ (p i).support, ∃ v ∈ (q i).support, v ∈ B j) ∧
      (∀ i, ∀ v ∈ (q i).support, ∃ j ∈ (p i).support, v ∈ B j) ∧
      {u | ∃ i, u ∈ (p i).support}.ncard ≤ {v | ∃ i, v ∈ (q i).support}.ncard := by
  choose q hq len hit stay using fun i =>
    link_minor_path B conn sep links (p i) (hp i) (a i) (b i)
  have separate : ∀ i j, i ≠ j → List.Disjoint (q i).support (q j).support := by
    intro i j ij v vi vj
    obtain ⟨r, ri, vr⟩ := stay i v vi
    obtain ⟨s, sj, vs⟩ := stay j v vj
    have rs : r ≠ s := by
      rintro rfl
      exact apart i j ij ri sj
    exact Set.disjoint_left.mp (sep r s rs) vr vs
  refine ⟨q, hq, separate, len, hit, stay, ?_⟩
  rw [packing_card p hp apart, packing_card q hq separate]
  exact Finset.sum_le_sum (fun i _ => Nat.succ_le_succ (len i))

/-- Any coverage upper bound for at most `k` paths passes to every
minor presented by disjoint connected branch sets and links. -/
theorem link_minor_capacity (B : W → Set V) (conn : ∀ i, (G.induce (B i)).Connected)
    (sep : ∀ i j, i ≠ j → Disjoint (B i) (B j))
    (links : ∀ ⦃i j⦄, H.Adj i j → ∃ u : B i, ∃ v : B j, G.Adj u.val v.val)
    {k b : ℕ} (bound : pathCapacity G k b) : pathCapacity H k b := by
  intro m few x y p hp apart
  let pick := fun i => Classical.choice (conn i).nonempty
  obtain ⟨q, hq, separate, _, _, _, covered⟩ :=
    link_minor_packing B conn sep links p hp apart (fun i => pick (x i)) (fun i => pick (y i))
  exact covered.trans (bound m few _ _ q hq separate)

end Erdos64
