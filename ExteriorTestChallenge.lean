module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Combinatorics.SimpleGraph.Maps

/-! Independent specifications for the three-link exterior test.
The region indices are 0,1,2,3,4,5,6 for the singleton, triangle,
original 7, original 15, K, A and B respectively. The distinguished
port is assigned to position h. Pair i omits position i. -/
@[expose] public section
namespace Erdos64

def regionCount (r : Fin 7) (h i : Fin 3) (d : ℕ) : Prop :=
  if r = 0 then d = 1
  else if r = 1 then 2 ≤ d ∧ d ≤ 3
  else if r = 2 then (4 ≤ d ∧ d ≤ 7) ∨ (i ≠ h ∧ d = 3)
  else if r = 3 then (6 ≤ d ∧ d ≤ 15) ∨ (i ≠ h ∧ 4 ≤ d ∧ d ≤ 5)
  else if r = 4 then 3 ≤ d ∧ d ≤ 7
  else if r = 5 then 3 ≤ d ∧ d ≤ 8
  else (4 ≤ d ∧ d ≤ 8) ∨ (i = h ∧ d = 3)

def exteriorBlocked (M : Fin 3 → ℕ → Prop) (r : Fin 7) (h : Fin 3) : Prop :=
  ∃ i d, regionCount r h i d ∧ M i d

def exteriorMeets (M : Fin 3 → ℕ → Prop) (l u : ℕ) : Prop :=
  ∃ i d, (l ≤ d ∧ d ≤ u) ∧ M i d

def exteriorTwo (M : Fin 3 → ℕ → Prop) (l u : ℕ) : Prop :=
  ∃ i j, i ≠ j ∧ (∃ d, (l ≤ d ∧ d ≤ u) ∧ M i d) ∧
                    (∃ d, (l ≤ d ∧ d ≤ u) ∧ M j d)

theorem exterior_test (M : Fin 3 → ℕ → Prop) :
    ((∀ h, exteriorBlocked M 0 h) ↔ ∃ i, M i 1) ∧
    ((∀ h, exteriorBlocked M 1 h) ↔ exteriorMeets M 2 3) ∧
    ((∀ h, exteriorBlocked M 2 h) ↔ exteriorMeets M 4 7 ∨ exteriorTwo M 3 3) ∧
    ((∀ h, exteriorBlocked M 3 h) ↔ exteriorMeets M 6 15 ∨ exteriorTwo M 4 5) ∧
    ((∀ h, exteriorBlocked M 4 h) ↔ exteriorMeets M 3 7) ∧
    ((∀ h, exteriorBlocked M 5 h) ↔ exteriorMeets M 3 8) ∧
    ((∀ h, exteriorBlocked M 6 h) ↔ exteriorMeets M 4 8 ∨ ∀ i, M i 3) := by
  sorry

open SimpleGraph
variable {V : Type}

def exteriorForbidden (G : SimpleGraph V) (side : V → Bool) (b : Fin 3 → V)
    (active : Fin 3 → Prop) (P : Set ℕ) (i : Fin 3) (d : ℕ) : Prop :=
  active (i+1) ∧ active (i+2) ∧ 1 ≤ d ∧ d ≤ 15 ∧
    ∃ q : G.Walk (b (i+1)) (b (i+2)), q.IsPath ∧
      (∀ x ∈ q.support, side x = false) ∧ q.length + 1 + d ∈ P

theorem exterior_crossing (G : SimpleGraph V) (side : V → Bool) (b a : Fin 3 → V)
    (active : Fin 3 → Prop) (P : Set ℕ) (r : Fin 7) (h : Fin 3)
    (ext : ∀ i, side (b i) = false) (ins : ∀ i, side (a i) = true)
    (inj : Function.Injective b)
    (link : ∀ i, active i → G.Adj (b i) (a i))
    (only : ∀ x y, G.Adj x y → side x = false → side y = true →
      ∃ i, active i ∧ x = b i ∧ y = a i)
    (table : ∀ i, active (i+1) → active (i+2) → ∀ d,
      regionCount r h i d ↔ ∃ t : G.Walk (a (i+1)) (a (i+2)),
        t.IsPath ∧ (∀ x ∈ t.support, side x = true) ∧ t.length + 1 = d) :
    exteriorBlocked (exteriorForbidden G side b active P) r h ↔
      ∃ (u : V) (p : G.Walk u u), p.IsCycle ∧ p.length ∈ P ∧
        ∃ x y, s(x,y) ∈ p.edges ∧ side x ≠ side y := by
  sorry

theorem exterior_domination (M : Fin 3 → ℕ → Prop) (h : Fin 3)
    (safe : ¬ exteriorBlocked M 4 h ∨ ¬ exteriorBlocked M 5 h) :
    ∀ j, ¬ exteriorBlocked M 2 j := by
  sorry

theorem exterior_single_pair (M : Fin 3 → ℕ → Prop) (i : Fin 3)
    (single : ∀ j d, M j d → j = i)
    (blocked : ∀ r : Fin 7, r.val < 4 → ∀ h, exteriorBlocked M r h) :
    M i 1 ∧ (∃ d, (2 ≤ d ∧ d ≤ 3) ∧ M i d) ∧
    (∃ d, (4 ≤ d ∧ d ≤ 7) ∧ M i d) ∧
    (∃ d, (6 ≤ d ∧ d ≤ 15) ∧ M i d) := by
  sorry

theorem exterior_B (G : SimpleGraph V) (side : V → Bool) (b : Fin 3 → V)
    (active : Fin 3 → Prop) (P : Set ℕ)
    (inj : Function.Injective b)
    (powers : ∀ p ∈ P, ∃ k : ℕ, 2 ≤ k ∧ p = 2^k)
    (safe : ¬ exteriorBlocked (exteriorForbidden G side b active P) 6 0)
    (blocked : ∀ h, exteriorBlocked (exteriorForbidden G side b active P) 2 h) :
    (∀ j, active j) ∧
    (∀ i, exteriorForbidden G side b active P i 3 ↔ i ≠ 0) ∧
    (∀ i d, 4 ≤ d → d ≤ 8 → ¬ exteriorForbidden G side b active P i d) ∧
    ∀ i : Fin 3, i ≠ 0 →
      ∃ (q : G.Walk (b (i+1)) (b (i+2))) (k : ℕ), q.IsPath ∧
        (∀ x ∈ q.support, side x = false) ∧ 3 ≤ k ∧ 2^k ∈ P ∧
        q.length + 1 + 3 = 2^k ∧
        ∀ (j : Fin 3) (t : G.Walk (b (j+1)) (b (j+2))), t.IsPath →
          (∀ x ∈ t.support, side x = false) → q.length ≤ t.length ∨ t.length + 6 ≤ q.length := by
  sorry

def exteriorGraphB : SimpleGraph (Fin 8) :=
  SimpleGraph.fromRel fun x y =>
    (x,y) ∈ [(0,3),(0,4),(1,5),(1,6),(2,5),(2,7),(3,4),(3,6),(3,7),(4,5),(6,7)]

theorem exterior_B_spectrum (i : Fin 3) (d : ℕ) :
    regionCount 6 0 i d ↔ ∃ t : exteriorGraphB.Walk
      ((i+1).castLE (show 3 ≤ 8 by decide)) ((i+2).castLE (show 3 ≤ 8 by decide)),
        t.IsPath ∧ t.length + 1 = d := by
  sorry

theorem exterior_B_safe (G : SimpleGraph V) (side : V → Bool) (b : Fin 3 → V)
    (active : Fin 3 → Prop) (P : Set ℕ) (site : exteriorGraphB →g G)
    (inj : Function.Injective b) (emb : Function.Injective site)
    (ext : ∀ i, side (b i) = false) (ins : ∀ j, side (site j) = true)
    (link : ∀ i, active i → G.Adj (b i) (site (i.castLE (show 3 ≤ 8 by decide))))
    (free : ∀ (x : V) (c : G.Walk x x), c.IsCycle → c.length ∉ P) :
    ¬ exteriorBlocked (exteriorForbidden G side b active P) 6 0 := by
  sorry

end Erdos64
