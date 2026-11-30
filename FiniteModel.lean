module

public import Certificates
public import Mathlib.Combinatorics.SimpleGraph.Finite

@[expose] public section

/-!
# Finite graph models and indexed uniform subdivisions

These structures expose the exact data required by the generic covering and
cycle-expansion argument. All concrete instances are obtained from finite
propositions checked by Lean's ordinary kernel `decide` procedure. The Nat
path interface is derived from the finite-position checks, not postulated.
-/

set_option maxRecDepth 100000
set_option maxHeartbeats 8000000

namespace Erdos64

universe u

/-- A uniform K4 subdivision, with only canonical pairs `a < b` used. -/
structure UniformK4 {V : Type u} (G : SimpleGraph V) (L : Nat) where
  length_pos : 0 < L
  branch : Fin 4 → V
  branch_injective : Function.Injective branch
  path : Fin 4 → Fin 4 → Nat → V
  start : ∀ a b, a < b → path a b 0 = branch a
  finish : ∀ a b, a < b → path a b L = branch b
  path_adj : ∀ a b, a < b → ∀ j, j < L → G.Adj (path a b j) (path a b (j + 1))
  path_inj : ∀ a b, a < b → ∀ j k, j ≤ L → k ≤ L →
    path a b j = path a b k → j = k
  interior_avoids : ∀ a b, a < b → ∀ j, 0 < j → j < L →
    ∀ c, path a b j ≠ branch c
  interior_separation : ∀ a b c e, a < b → c < e → ∀ j k,
    0 < j → j < L → 0 < k → k < L →
    path a b j = path c e k → a = c ∧ b = e ∧ j = k

/-- Three internally disjoint paths of equal length between two branches. -/
structure UniformTheta {V : Type u} (G : SimpleGraph V) (L : Nat) where
  length_pos : 0 < L
  branch : Fin 2 → V
  branch_injective : Function.Injective branch
  path : Fin 3 → Nat → V
  start : ∀ i, path i 0 = branch 0
  finish : ∀ i, path i L = branch 1
  path_adj : ∀ i j, j < L → G.Adj (path i j) (path i (j + 1))
  path_inj : ∀ i j k, j ≤ L → k ≤ L → path i j = path i k → j = k
  interior_avoids : ∀ i j, 0 < j → j < L → ∀ c, path i j ≠ branch c
  interior_separation : ∀ i k j t, 0 < j → j < L → 0 < t → t < L →
    path i j = path k t → i = k ∧ j = t

/-- A finite form of `UniformK4`, suitable for exhaustive kernel checking.
The path values outside `0,...,L` carry no obligations and are never used. -/
structure FiniteK4Certificate {V : Type u} (G : SimpleGraph V) (L : Nat)
    (branch : Fin 4 → V) (path : Fin 4 → Fin 4 → Nat → V) : Prop where
  length_pos : 0 < L
  branch_injective : Function.Injective branch
  start : ∀ a b, a < b → path a b 0 = branch a
  finish : ∀ a b, a < b → path a b L = branch b
  path_adj : ∀ a b, a < b → ∀ j : Fin L,
    G.Adj (path a b j.val) (path a b (j.val + 1))
  path_inj : ∀ a b, a < b → ∀ j k : Fin (L + 1),
    path a b j.val = path a b k.val → j = k
  interior_avoids : ∀ a b, a < b → ∀ j : Fin (L + 1),
    0 < j.val → j.val < L → ∀ c, path a b j.val ≠ branch c
  interior_separation : ∀ a b c e, a < b → c < e → ∀ j k : Fin (L + 1),
    0 < j.val → j.val < L → 0 < k.val → k.val < L →
    path a b j.val = path c e k.val → a = c ∧ b = e ∧ j = k

/-- Pass from finite position checks to the unrestricted Nat-index interface. -/
def FiniteK4Certificate.toUniform {V : Type u} {G : SimpleGraph V} {L : Nat}
    {branch : Fin 4 → V} {path : Fin 4 → Fin 4 → Nat → V}
    (h : FiniteK4Certificate G L branch path) : UniformK4 G L where
  length_pos := h.length_pos
  branch := branch
  branch_injective := h.branch_injective
  path := path
  start := h.start
  finish := h.finish
  path_adj := by
    intro a b hab j hj
    exact h.path_adj a b hab ⟨j, hj⟩
  path_inj := by
    intro a b hab j k hj hk heq
    exact congrArg Fin.val (h.path_inj a b hab
      ⟨j, Nat.lt_succ_of_le hj⟩ ⟨k, Nat.lt_succ_of_le hk⟩ heq)
  interior_avoids := by
    intro a b hab j hj0 hjL c heq
    exact h.interior_avoids a b hab ⟨j, by omega⟩ hj0 hjL c heq
  interior_separation := by
    intro a b c e hab hce j k hj0 hjL hk0 hkL heq
    obtain ⟨ha, hb, hjk⟩ := h.interior_separation a b c e hab hce
      ⟨j, by omega⟩ ⟨k, by omega⟩ hj0 hjL hk0 hkL heq
    exact ⟨ha, hb, congrArg Fin.val hjk⟩

/-- Finite-position checking interface for the theta subdivision. -/
structure FiniteThetaCertificate {V : Type u} (G : SimpleGraph V) (L : Nat)
    (branch : Fin 2 → V) (path : Fin 3 → Nat → V) : Prop where
  length_pos : 0 < L
  branch_injective : Function.Injective branch
  start : ∀ i, path i 0 = branch 0
  finish : ∀ i, path i L = branch 1
  path_adj : ∀ i (j : Fin L), G.Adj (path i j.val) (path i (j.val + 1))
  path_inj : ∀ i (j k : Fin (L + 1)), path i j.val = path i k.val → j = k
  interior_avoids : ∀ i (j : Fin (L + 1)), 0 < j.val → j.val < L →
    ∀ c, path i j.val ≠ branch c
  interior_separation : ∀ i k (j t : Fin (L + 1)),
    0 < j.val → j.val < L → 0 < t.val → t.val < L →
    path i j.val = path k t.val → i = k ∧ j = t

def FiniteThetaCertificate.toUniform {V : Type u} {G : SimpleGraph V} {L : Nat}
    {branch : Fin 2 → V} {path : Fin 3 → Nat → V}
    (h : FiniteThetaCertificate G L branch path) : UniformTheta G L where
  length_pos := h.length_pos
  branch := branch
  branch_injective := h.branch_injective
  path := path
  start := h.start
  finish := h.finish
  path_adj := by
    intro i j hj
    exact h.path_adj i ⟨j, hj⟩
  path_inj := by
    intro i j k hj hk heq
    exact congrArg Fin.val (h.path_inj i
      ⟨j, Nat.lt_succ_of_le hj⟩ ⟨k, Nat.lt_succ_of_le hk⟩ heq)
  interior_avoids := by
    intro i j hj0 hjL c heq
    exact h.interior_avoids i ⟨j, by omega⟩ hj0 hjL c heq
  interior_separation := by
    intro i k j t hj0 hjL ht0 htL heq
    obtain ⟨hik, hjt⟩ := h.interior_separation i k
      ⟨j, by omega⟩ ⟨t, by omega⟩ hj0 hjL ht0 htL heq
    exact ⟨hik, congrArg Fin.val hjt⟩

/-- Interpret a checked census edge list as an actual Mathlib simple graph. -/
def graphOfEdges (edges : Cert.EdgeList) (h : Cert.SimpleCubic24 edges) :
    SimpleGraph (Fin 24) where
  Adj x y := Cert.Adj edges x.val y.val
  symm := ⟨by
    intro x y hxy
    exact hxy.elim Or.inr Or.inl⟩
  loopless := ⟨by
    intro x hxx
    rcases hxx with hx | hx
    · exact (Nat.lt_irrefl x.val) ((h.2.1 _ hx).1)
    · exact (Nat.lt_irrefl x.val) ((h.2.1 _ hx).1)⟩

instance (edges : Cert.EdgeList) (h : Cert.SimpleCubic24 edges) :
    DecidableRel (graphOfEdges edges h).Adj :=
  fun x y => inferInstanceAs (Decidable (Cert.Adj edges x.val y.val))

def baseGraph0 : SimpleGraph (Fin 24) := graphOfEdges Cert.base0 Cert.base0_simple_cubic

def baseGraph1 : SimpleGraph (Fin 24) := graphOfEdges Cert.base1 Cert.base1_simple_cubic

def baseGraph2 : SimpleGraph (Fin 24) := graphOfEdges Cert.base2 Cert.base2_simple_cubic

def baseGraph3 : SimpleGraph (Fin 24) := graphOfEdges Cert.base3 Cert.base3_simple_cubic

instance : DecidableRel baseGraph0.Adj := inferInstanceAs (DecidableRel (graphOfEdges _ _).Adj)
instance : DecidableRel baseGraph1.Adj := inferInstanceAs (DecidableRel (graphOfEdges _ _).Adj)
instance : DecidableRel baseGraph2.Adj := inferInstanceAs (DecidableRel (graphOfEdges _ _).Adj)
instance : DecidableRel baseGraph3.Adj := inferInstanceAs (DecidableRel (graphOfEdges _ _).Adj)

/-- Position of a canonical unordered pair in the six-path certificate. -/
def k4PathIndex (a b : Fin 4) : Nat :=
  match a.val, b.val with
  | 0, 1 => 0
  | 0, 2 => 1
  | 0, 3 => 2
  | 1, 2 => 3
  | 1, 3 => 4
  | 2, 3 => 5
  | _, _ => 0

/-- Read a vertex from the saved data. All used positions are independently
checked below against the actual graph; the default is irrelevant there. -/
def readPath (paths : List (List (Fin 24))) (i j : Nat) : Fin 24 :=
  (paths.getD i []).getD j 0

def base0Branch (a : Fin 2) : Fin 24 := ([0, 19] : List (Fin 24)).getD a.val 0

def base0Path (i : Fin 3) (j : Nat) : Fin 24 :=
  readPath [
    [0, 9, 21, 6, 20, 8, 18, 10, 19],
    [0, 15, 12, 3, 13, 5, 17, 1, 19],
    [0, 16, 4, 22, 7, 23, 11, 2, 19]] i.val j

theorem base0ThetaFinite : FiniteThetaCertificate baseGraph0 8 base0Branch base0Path where
  length_pos := by decide
  branch_injective := by decide
  start := by decide
  finish := by decide
  path_adj := by decide
  path_inj := by decide
  interior_avoids := by decide
  interior_separation := by decide

/-- The actual theta(8,8,8) subdivision in the first census graph. -/
def base0Theta8 : UniformTheta baseGraph0 8 := base0ThetaFinite.toUniform

def base1Branch (a : Fin 4) : Fin 24 := ([2, 3, 16, 18] : List (Fin 24)).getD a.val 0

def base1Path (a b : Fin 4) (j : Nat) : Fin 24 :=
  readPath [
    [2, 11, 21, 13, 3],
    [2, 22, 10, 1, 16],
    [2, 20, 0, 9, 18],
    [3, 12, 15, 6, 16],
    [3, 17, 7, 14, 18],
    [16, 8, 19, 4, 18]] (k4PathIndex a b) j

theorem base1K4Finite : FiniteK4Certificate baseGraph1 4 base1Branch base1Path where
  length_pos := by decide
  branch_injective := by decide
  start := by decide
  finish := by decide
  path_adj := by decide
  path_inj := by decide
  interior_avoids := by decide
  interior_separation := by decide

/-- A uniform length-four K4 subdivision in census graph 1. -/
def base1K4 : UniformK4 baseGraph1 4 := base1K4Finite.toUniform

def base2Branch (a : Fin 4) : Fin 24 := ([1, 5, 12, 19] : List (Fin 24)).getD a.val 0

def base2Path (a b : Fin 4) (j : Nat) : Fin 24 :=
  readPath [
    [1, 15, 0, 13, 5],
    [1, 17, 2, 22, 12],
    [1, 9, 18, 3, 19],
    [5, 16, 8, 23, 12],
    [5, 14, 21, 6, 19],
    [12, 4, 20, 7, 19]] (k4PathIndex a b) j

theorem base2K4Finite : FiniteK4Certificate baseGraph2 4 base2Branch base2Path where
  length_pos := by decide
  branch_injective := by decide
  start := by decide
  finish := by decide
  path_adj := by decide
  path_inj := by decide
  interior_avoids := by decide
  interior_separation := by decide

/-- A uniform length-four K4 subdivision in census graph 2. -/
def base2K4 : UniformK4 baseGraph2 4 := base2K4Finite.toUniform

def base3Branch (a : Fin 4) : Fin 24 := ([0, 4, 17, 21] : List (Fin 24)).getD a.val 0

def base3Path (a b : Fin 4) (j : Nat) : Fin 24 :=
  readPath [
    [0, 15, 8, 19, 4],
    [0, 7, 16, 2, 17],
    [0, 14, 22, 12, 21],
    [4, 18, 10, 3, 17],
    [4, 11, 23, 6, 21],
    [17, 9, 20, 5, 21]] (k4PathIndex a b) j

theorem base3K4Finite : FiniteK4Certificate baseGraph3 4 base3Branch base3Path where
  length_pos := by decide
  branch_injective := by decide
  start := by decide
  finish := by decide
  path_adj := by decide
  path_inj := by decide
  interior_avoids := by decide
  interior_separation := by decide

/-- A uniform length-four K4 subdivision in census graph 3. -/
def base3K4 : UniformK4 baseGraph3 4 := base3K4Finite.toUniform

end Erdos64

#print axioms Erdos64.base0Theta8
#print axioms Erdos64.base1K4
#print axioms Erdos64.base2K4
#print axioms Erdos64.base3K4
