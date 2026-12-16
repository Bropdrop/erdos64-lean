import Std

namespace OzzyTurn

/-- Equality or adjacency is an equivalence on the vertices of a matching. -/
def matchingBlocks {A : Type} (edge : A → A → Prop)
    (symm : ∀ {x y}, edge x y → edge y x)
    (unique : ∀ {x y z}, edge x y → edge x z → y = z) : Setoid A where
  r x y := x = y ∨ edge x y
  iseqv := {
    refl := fun _ => Or.inl rfl
    symm := fun h => h.elim (fun e => Or.inl e.symm) (fun e => Or.inr (symm e))
    trans := by
      intro x y z h k
      rcases h with rfl | h
      · exact k
      rcases k with rfl | k
      · exact Or.inr h
      exact Or.inl (unique (symm h) k)
  }

/-- Once pairwise overlap is localized to triangle blocks, one endpoint
block captures every witness through the turn, irrespective of degree. -/
theorem fixedBlock {A B : Type} (L : Setoid A) (R : Setoid B)
    (used : A → B → Prop) (u : A) (v : B) (huv : used u v)
    (pairwise : ∀ a b c d, used a b → used c d → L.r a c ∨ R.r b d) :
    (∀ a b, used a b → L.r a u) ∨ (∀ a b, used a b → R.r b v) := by
  classical
  by_cases left : ∀ a b, used a b → L.r a u
  · exact Or.inl left
  · apply Or.inr
    intro c d hcd
    apply Classical.byContradiction
    intro hd
    have hc := (pairwise c d u v hcd huv).resolve_right hd
    apply left
    intro a b hab
    rcases pairwise a b u v hab huv with ha | hb
    · exact ha
    · rcases pairwise a b c d hab hcd with hac | hbd
      · exact L.trans hac hc
      · exact False.elim (hd (R.trans (R.symm hbd) hb))

/-- If every two endpoint choices agree somewhere, one endpoint choice is fixed. -/
theorem fixedExtension {A B : Type} (used : A → B → Prop)
    (u : A) (v : B) (huv : used u v)
    (pairwise : ∀ a b c d, used a b → used c d → a = c ∨ b = d) :
    (∀ a b, used a b → a = u) ∨ (∀ a b, used a b → b = v) :=
  fixedBlock ⟨Eq, ⟨Eq.refl, Eq.symm, Eq.trans⟩⟩
    ⟨Eq, ⟨Eq.refl, Eq.symm, Eq.trans⟩⟩ used u v huv pairwise

/-- Two distinct common neighbors of distinct vertices form a square.
Expressing square exclusion in this form gives matching blocks on N(p). -/
def neighborBlocks {V : Type} (adjacent : V → V → Prop)
    (symm : ∀ {x y}, adjacent x y → adjacent y x)
    (loopless : ∀ x, ¬ adjacent x x)
    (squareFree : ∀ {x y a b}, x ≠ y →
      adjacent x a → adjacent y a → adjacent x b → adjacent y b → a = b)
    (p : V) : Setoid {v : V // adjacent p v} :=
  matchingBlocks (fun x y => adjacent x.val y.val) (fun h => symm h) (by
    intro x y z hxy hxz
    apply Subtype.ext
    apply Classical.byContradiction
    intro hyz
    have h := squareFree hyz (symm y.property) (symm z.property) (symm hxy) (symm hxz)
    have hx := x.property
    rw [← h] at hx
    exact loopless p hx)

/-- Undirected edges of the negative control, with vertices numbered 0 to 7. -/
def edges : List (Nat × Nat) :=
  [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(2,6),(6,3),(3,7),(7,0)]

abbrev Edges := List (Nat × Nat)

def adj (graph : Edges) (u v : Nat) : Bool := graph.contains (u,v) || graph.contains (v,u)

/-- Search for a simple cycle by extending a distinct-vertex path by fresh
vertices, testing the closing edge only when the desired length is reached. -/
def closes (graph : Edges) (order start last : Nat) (seen : List Nat) : Nat → Bool
  | 0 => adj graph last start
  | n+1 => (List.range order).any fun v =>
      adj graph last v && !seen.contains v && closes graph order start v (v :: seen) n

def hasLength (graph : Edges) (order n : Nat) : Bool :=
  n ≥ 3 && (List.range order).any fun s => closes graph order s s [s] (n-1)

theorem fixtureSpectrum :
    (List.range 9).filter (hasLength edges 8) = [3,5,6,7] := by decide

def sevenFixture : Edges :=
  [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,4),(2,6),(5,6)]

theorem sevenFixtureSpectrum :
    (List.range 8).filter (hasLength sevenFixture 7) = [3,5,6] := by decide

def overlapGraph (a b c : Nat) : Edges :=
  [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(2,a),(a,b),(b,c),(c,0)]

/-- Fresh interior labels are assigned by position. The inequalities select
simple detours whose first and last edges both differ. -/
theorem overlapControls :
    [3,4,5,6].all (fun a => [3,4,5,7].all (fun b => [3,4,5,8].all (fun c =>
      a == b || b == c || a == c || a == 3 || c == 5 ||
      [3,4,8].any (hasLength (overlapGraph a b c) 9)))) = true := by
  decide

/-- For a pair of hexagons through a turn, either their union has a
square or octagon, or the two extension neighbors coincide or are
adjacent at one end of the turn. -/
theorem overlapTriangleEdges :
    [3,4,5,6].all (fun a => [3,4,5,7].all (fun b => [3,4,5,8].all (fun c =>
      a == b || b == c || a == c || a == 3 || c == 5 ||
      adj (overlapGraph a b c) 3 a || adj (overlapGraph a b c) 5 c ||
      [4,8].any (hasLength (overlapGraph a b c) 9)))) = true := by
  decide

def crossingGraph (a b : Nat) : Edges :=
  [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(0,6),(6,7),(7,3),(1,a),(a,b),(b,4)]

/-- The second detour uses two distinct interiors. Each old interior may
be used in either position, and unused positions receive fresh labels. -/
theorem crossingControls :
    [(8,9),(6,9),(7,9),(8,6),(8,7),(6,7),(7,6)].all
      (fun (a,b) => [3,4,8].any (hasLength (crossingGraph a b) 10)) = true := by
  decide

end OzzyTurn
