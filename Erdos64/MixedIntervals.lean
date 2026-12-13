module

public import Erdos64.TwoBridges
public import Erdos64.ContactTree
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Card

/-!
# Counting short intervals joining distinct reserved sets

For two intervals with the same ordered pair of exterior sets and the
same parity bit, the complementary cycle preserves parity. Equality
in the longest-cycle comparison produces an eight-cycle on the other
two arcs. Only disjoint connected sets are needed outside the cycle.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph Finset

/-- For a parity-preserving exchange of two short arcs on a longest
even cycle the two omitted arcs and the two new paths give an eight-cycle. -/
theorem crossing_eight {V : Type} (G : SimpleGraph V) {a : V} (A : G.Walk a a)
    (cycle : A.IsCycle) (even : A.length % 2 = 0)
    (longest : ∀ v : V, ∀ C : G.Walk v v, C.IsCycle → C.length % 2 = 0 → C.length ≤ A.length)
    (i j k l : ℕ) (ij : i < j) (jk : j < k) (kl : k < l) (last : l < A.length)
    (short : j - i + (l - k) ≤ 4)
    (p : G.Walk (A.getVert i) (A.getVert k)) (q : G.Walk (A.getVert j) (A.getVert l))
    (hp : p.IsPath) (hq : q.IsPath) (sep : p.support.Disjoint q.support)
    (offp : ∀ z ∈ p.support, z ∈ A.support → z = A.getVert i ∨ z = A.getVert k)
    (offq : ∀ z ∈ q.support, z ∈ A.support → z = A.getVert j ∨ z = A.getVert l)
    (size : 4 ≤ p.length + q.length)
    (parity : (p.length + q.length) % 2 = (j - i + (l - k)) % 2) :
    ∃ C : G.Walk (A.getVert i) (A.getVert i), C.IsCycle ∧ C.length = 8 := by
  obtain ⟨D, hd, dl, _⟩ := two_bridges_complement G A cycle i j k l ij jk kl last
    p q hp hq sep offp offq
  have bound := longest _ D hd (by omega)
  obtain ⟨C, hc, cl, _⟩ := two_bridges G A i j k l ij (by omega) kl.ne
    (by omega) (cycle.isPath_take (by omega)) p q hp hq sep offp offq
  rw [Nat.dist_eq_sub_of_le kl.le] at cl
  exact ⟨C, hc, by omega⟩

/-- Count a disjoint sequence of one- and two-edge intervals in a longest
even cycle in a graph without an eight-cycle. Its two ends have neighbors
in distinct members of a fixed family of disjoint connected exterior sets.
The sets need not be components, and degrees are unrestricted. -/
theorem mixed_interval_bound {V : Type} (G : SimpleGraph V) {a : V} (A : G.Walk a a)
    (cycle : A.IsCycle) (even : A.length % 2 = 0)
    (longest : ∀ v : V, ∀ C : G.Walk v v, C.IsCycle → C.length % 2 = 0 → C.length ≤ A.length)
    (no8 : ∀ v : V, ∀ C : G.Walk v v, C.IsCycle → C.length ≠ 8)
    (t m : ℕ) (S : Fin t → Set V) (connected : ∀ u, (G.induce (S u)).Connected)
    (outside : ∀ u, ∀ z ∈ A.support, z ∉ S u)
    (separate : ∀ u v, u ≠ v → ∀ z ∈ S u, z ∉ S v)
    (x y : Fin m → ℕ) (width : ∀ i, x i < y i ∧ y i ≤ x i + 2)
    (last : ∀ i, y i < A.length) (ordered : ∀ i j, i < j → y i < x j)
    (r s : Fin m → Fin t) (mixed : ∀ i, r i ≠ s i)
    (left : ∀ i, ∃ z ∈ S (r i), G.Adj (A.getVert (x i)) z)
    (right : ∀ i, ∃ z ∈ S (s i), G.Adj (A.getVert (y i)) z) :
    m ≤ 2 * (t * (t - 1)) := by
  choose f route using fun u => contact_tree G A (S u) (connected u) (outside u)
  let bit (i : Fin m) : Fin 2 :=
    ⟨(y i - x i + f (r i) (x i) + f (s i) (y i)) % 2, by omega⟩
  let code (i : Fin m) := (bit i, r i, s i)
  have diff (h k : ℕ) (lt : h < k) (b : k < A.length) : A.getVert h ≠ A.getVert k := by
    intro eq
    have same := cycle.getVert_injOn' (x₁ := h) (x₂ := k) (by
      rw [Set.mem_ofPred_eq]; omega) (by rw [Set.mem_ofPred_eq]; omega) eq
    omega
  have unique (i j : Fin m) (ij : i < j) (eq : code i = code j) : False := by
    obtain ⟨bits, rs, ss⟩ : bit i = bit j ∧ r i = r j ∧ s i = s j := by
      simpa only [code, Prod.mk.injEq] using eq
    have wi := width i
    have wj := width j
    have gap := ordered i j ij
    have endj := last j
    have lij := diff (x i) (x j) (by omega) (by omega)
    have rij := diff (y i) (y j) (by omega) endj
    obtain ⟨p, hp, lp, ep, sp⟩ := route (r i) (x i) (x j) lij (left i)
      (by rw [rs]; exact left j)
    obtain ⟨q, hq, lq, eq', sq⟩ := route (s i) (y i) (y j) rij (right i)
      (by rw [ss]; exact right j)
    have op (z) (zp : z ∈ p.support) (za : z ∈ A.support) :
        z = A.getVert (x i) ∨ z = A.getVert (x j) :=
      (sp z zp).imp_right fun h => h.resolve_right (outside _ z za)
    have oq (z) (zq : z ∈ q.support) (za : z ∈ A.support) :
        z = A.getVert (y i) ∨ z = A.getVert (y j) :=
      (sq z zq).imp_right fun h => h.resolve_right (outside _ z za)
    have sep : p.support.Disjoint q.support := by
      intro z zp zq
      by_cases za : z ∈ A.support
      · rcases op z zp za with e | e <;> rcases oq z zq za with h | h
        · exact diff _ _ wi.1 (last i) (e.symm.trans h)
        · exact diff _ _ (by omega) endj (e.symm.trans h)
        · exact diff _ _ gap (by omega) (h.symm.trans e)
        · exact diff _ _ wj.1 endj (e.symm.trans h)
      · have notPos (k : ℕ) : z ≠ A.getVert k := fun e => za (e.symm ▸ A.getVert_mem_support k)
        exact separate _ _ (mixed i) z
          (((sp z zp).resolve_left (notPos _)).resolve_left (notPos _))
          (((sq z zq).resolve_left (notPos _)).resolve_left (notPos _))
    have be := congrArg Fin.val bits
    simp only [bit, ← rs, ← ss] at be
    obtain ⟨C, hc, len⟩ := crossing_eight G A cycle even longest (x i) (y i) (x j) (y j)
      wi.1 gap wj.1 endj (by omega) p q hp hq sep op oq (by omega) (by omega)
    exact no8 _ C hc len
  have bound := Finset.card_le_card_of_injOn
    (s := (univ : Finset (Fin m))) (t := (univ : Finset (Fin 2)) ×ˢ
      (univ : Finset (Fin t)).offDiag) code
    (fun i _ => mem_product.mpr ⟨mem_univ _, mem_offDiag.mpr ⟨mem_univ _, mem_univ _, mixed i⟩⟩)
    (by
      intro i _ j _ e
      rcases lt_trichotomy i j with h | h | h
      · exact (unique i j h e).elim
      · exact h
      · exact (unique j i h e.symm).elim)
  simpa only [card_product, offDiag_card, card_fin, Nat.mul_sub, Nat.mul_one] using bound

end Erdos64
