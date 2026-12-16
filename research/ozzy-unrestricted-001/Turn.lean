import Std

namespace OzzyTurn

/-- If every two endpoint choices agree somewhere, one endpoint choice is fixed. -/
theorem fixedExtension {A B : Type} (used : A → B → Prop)
    (u : A) (v : B) (huv : used u v)
    (pairwise : ∀ a b c d, used a b → used c d → a = c ∨ b = d) :
    (∀ a b, used a b → a = u) ∨ (∀ a b, used a b → b = v) := by
  classical
  by_cases left : ∀ a b, used a b → a = u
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
      · exact hac.trans hc
      · exact False.elim (hd (hbd.symm.trans hb))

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

def overlapGraph (a b c : Nat) : Edges :=
  [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(2,a),(a,b),(b,c),(c,0)]

/-- Fresh interior labels are assigned by position. The inequalities select
simple detours whose first and last edges both differ. -/
theorem overlapControls :
    [3,4,5,6].all (fun a => [3,4,5,7].all (fun b => [3,4,5,8].all (fun c =>
      a == b || b == c || a == c || a == 3 || c == 5 ||
      [3,4,8].any (hasLength (overlapGraph a b c) 9)))) = true := by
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
