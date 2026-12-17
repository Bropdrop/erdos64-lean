module

public import Erdos64.PathIntersection
import all Erdos64.TwoBridges

/-!
Finite local checks for TERMINAL.md. Vertices 0, 1, 2 form the terminal
turn, with 1 the terminal. The exterior is represented by its length.
-/
@[expose] public section
namespace OzzyTerminal

abbrev Graph := List (Nat × Nat)
abbrev Path := List Nat

def hexagon : Graph := [(0,1), (1,2), (2,3), (3,4), (4,5), (5,0)]
def shapeA : Graph := hexagon ++ [(2,6), (6,3), (4,0)]
def shapeB : Graph := hexagon ++ [(2,4), (3,8), (8,0)]
def shapeC : Graph := hexagon ++ [(2,6), (6,3), (3,8), (8,0)]
def plusB : Graph := shapeB ++ [(3,9), (9,8)]
def plusC : Graph := shapeC ++ [(6,9), (9,5)]

def replacementR : Graph :=
  [(4,5), (4,12), (5,11), (6,10), (6,12), (8,11), (10,11), (10,12)]
def replacementS : Graph :=
  [(3,4), (3,12), (3,13), (4,11), (8,10), (8,13), (9,11), (9,12),
   (10,11), (12,13)]

def neighbors (g : Graph) (v : Nat) : List Nat :=
  g.filterMap fun (a,b) => if a == v then some b else if b == v then some a else none

/-- Accumulate a path in reverse order. Stop at the first arrival.
The longest path in any listed graph has at most eight edges. -/
def extend (g : Graph) (stop : Nat) (ban : Option Nat)
    (v : Nat) (seen : Path) : Nat → List Path
  | 0 => if v == stop then [seen] else []
  | fuel + 1 =>
    if v == stop then [seen] else
    (neighbors g v).flatMap fun w =>
      if ban == some w || seen.contains w then []
      else extend g stop ban w (w :: seen) fuel

def paths (g : Graph) (a b : Nat) (ban : Option Nat := none) : List Path :=
  if ban == some a then [] else extend g b ban a [a] 8

def free (g : Graph) : Bool :=
  g.all fun (a,b) => (paths g a b).all fun p => p.length != 4 && p.length != 8

inductive Visit where
  | one (a b : Nat) (avoid : Option Nat := none)
  | two (a b c d : Nat)

open Visit

/-- Number of local edges and whether the system visits the terminal. -/
def records (g : Graph) : Visit → List (Nat × Bool)
  | one a b avoid => (paths g a b avoid).map fun p => (p.length - 1, p.contains 1)
  | two a b c d =>
    (paths g a b).flatMap fun p =>
      (paths g c d).filterMap fun q =>
        if p.any q.contains then none
        else some (p.length + q.length - 2, p.contains 1 || q.contains 1)

def oldEdge (g : Graph) : Visit → Bool
  | one a b _ => (neighbors g a).contains b
  | two .. => false

def offers (rows : List (Nat × Bool)) (n : Nat) : Bool :=
  rows.any fun r => r.1 == n

def transfer (g h : Graph) (q : Visit) : Bool :=
  let old := records g q
  (records h q).all fun (n,_) =>
    offers old n ||
      (old.contains (n+2,true) &&
        (n >= 4 || (n == 3 && oldEdge g q) || (n == 2 && offers old 6)))

/-- The check applies to arbitrary exterior lengths. A one-edge exterior
cannot duplicate an old internal edge. The exclusion of eight is needed
when an internal contribution of two meets an exterior of length two. -/
theorem forcedShift {g h : Graph} {q : Visit} {n outside k : Nat} {flag : Bool}
    (ok : transfer g h q = true) (used : (n,flag) ∈ records h q)
    (pos : 0 < outside) (simple : oldEdge g q = true → outside ≠ 1)
    (power : 2 ≤ k) (total : n + outside = 2 ^ k)
    (noPower : ∀ d, offers (records g q) d = true → d + outside ≠ 2 ^ k)
    (noEight : offers (records g q) 6 = true → 6 + outside ≠ 8) :
    3 ≤ k ∧ (n + 2, true) ∈ records g q ∧ n + 2 + outside = 2 ^ k + 2 := by
  have covered := List.all_eq_true.mp ok _ used
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq,
    List.contains_iff_mem] at covered
  rcases covered with same | ⟨shifted, size⟩
  · exact False.elim (noPower n same total)
  refine ⟨?_, shifted, by omega⟩
  by_cases hk : k = 2
  · subst k
    have four : n + outside = 4 := total
    rcases size with (large | ⟨three, edge⟩) | ⟨two, six⟩
    · omega
    · exact False.elim (simple edge (by omega))
    · exact False.elim (noEight six (by omega))
  · omega

def casesR : List Visit :=
  [one 4 5, one 4 6, one 4 8, one 5 6, one 5 8, one 6 8,
   one 4 6 (some 5), one 4 8 (some 5), one 6 8 (some 5),
   two 4 5 6 8, two 4 6 5 8, two 4 8 5 6]

def casesS : List Visit :=
  [one 3 4, one 3 8, one 3 9, one 4 8, one 4 9, one 8 9,
   one 4 8 (some 3), one 4 9 (some 3), one 8 9 (some 3),
   two 3 4 8 9, two 3 8 4 9, two 3 9 4 8]

theorem transferR : casesR.all (transfer shapeC replacementR) = true := by decide
theorem transferS : casesS.all (transfer plusC replacementS) = true := by decide
theorem internalCycles : [shapeA, replacementR, replacementS].all free = true := by decide

def spectrum (g : Graph) (a b : Nat) : List Nat :=
  (List.range 9).filter (offers (records g (.one a b)))

theorem smallSpectra :
    spectrum shapeA 5 6 = [3,4,5,6] ∧
    (4, true) ∈ records shapeA (.one 5 6) ∧
    spectrum shapeB 5 8 = [2,3,4,5,6] ∧
    spectrum plusB 5 9 = [3,4,5,6,7] := by decide

/-! Interpret old path records in an arbitrary ambient graph. -/

open SimpleGraph

variable {V : Type} {G : SimpleGraph V} {g h : Graph} {f : Nat → V}

def active (g : Graph) (i : Nat) : Prop := ∃ j, i ∈ neighbors g j

/-- Only labels actually used in the old patch need be distinct. -/
structure Model (g : Graph) (G : SimpleGraph V) (f : Nat → V) : Prop where
  edge : ∀ i j, j ∈ neighbors g i → G.Adj (f j) (f i)
  inj : ∀ i j, active g i → active g j → f i = f j → i = j

private theorem extend_sound (M : Model g G f) {a b v : Nat} {ban : Option Nat}
    {seen result : Path} {fuel : Nat} (walk : G.Walk (f v) (f a))
    (simple : walk.IsPath) (support : walk.support = seen.map f)
    (inside : ∀ i ∈ seen, active g i ∧ ban ≠ some i)
    (found : result ∈ extend g b ban v seen fuel) :
    (∃ p : G.Walk (f b) (f a), p.IsPath ∧ p.support = result.map f) ∧
    ∀ i ∈ result, active g i ∧ ban ≠ some i := by
  induction fuel generalizing v seen with
  | zero =>
    simp only [extend] at found
    split at found
    · rename_i eq
      obtain rfl := beq_iff_eq.mp eq
      obtain rfl := List.mem_singleton.mp found
      exact ⟨⟨walk,simple,support⟩,inside⟩
    · contradiction
  | succ fuel ih =>
    rw [extend] at found
    split at found
    · rename_i eq
      obtain rfl := beq_iff_eq.mp eq
      obtain rfl := List.mem_singleton.mp found
      exact ⟨⟨walk,simple,support⟩,inside⟩
    obtain ⟨w, hw, next⟩ := List.mem_flatMap.mp found
    split at next
    · contradiction
    rename_i fresh
    simp only [Bool.or_eq_true, beq_iff_eq, List.contains_iff_mem, not_or] at fresh
    have act : active g w := ⟨v,hw⟩
    have unused : f w ∉ walk.support := by
      rw [support, List.mem_map]
      rintro ⟨i, hi, eq⟩
      exact fresh.2 (M.inj i w (inside i hi).1 act eq ▸ hi)
    refine ih (walk.cons (M.edge v w hw)) (simple.cons unused) ?_ ?_ next
    · simp only [Walk.support_cons, support, List.map_cons]
    · intro i hi
      rcases List.mem_cons.mp hi with rfl | hi
      · exact ⟨act, fresh.1⟩
      · exact inside i hi

theorem paths_sound (M : Model g G f) {a b : Nat} {ban : Option Nat} {p : Path}
    (start : active g a) (found : p ∈ paths g a b ban) :
    (∃ w : G.Walk (f b) (f a), w.IsPath ∧ w.support = p.map f) ∧
    ∀ i ∈ p, active g i ∧ ban ≠ some i := by
  unfold paths at found
  split at found
  · contradiction
  rename_i allowed
  exact extend_sound M .nil .nil rfl
    (by simpa only [List.mem_singleton, forall_eq, beq_iff_eq] using
      And.intro start (mt beq_iff_eq.mpr allowed)) found

/-- Each recorded internal path system can be closed along the same
exterior with the indicated length and terminal visit. -/
def Realizes (G : SimpleGraph V) (x : V) (g : Graph) (q : Visit) (outside : ℕ) : Prop :=
  ∀ d flag, (d,flag) ∈ records g q → 3 ≤ d + outside →
    ∃ a, ∃ w : G.Walk a a, w.IsCycle ∧ w.length = d + outside ∧
      (flag = true → x ∈ w.support)

theorem shifted_cycle {q : Visit} {n outside k : ℕ} {flag : Bool} {x : V}
    (ok : transfer g h q = true) (used : (n,flag) ∈ records h q)
    (pos : 0 < outside) (simple : oldEdge g q = true → outside ≠ 1)
    (power : 2 ≤ k) (total : n + outside = 2 ^ k)
    (hf : ¬ Erdos64.HasDyadicCycle G) (real : Realizes G x g q outside) :
    3 ≤ k ∧ ∃ a, ∃ w : G.Walk a a, w.IsCycle ∧ w.length = 2 ^ k + 2 ∧ x ∈ w.support := by
  have miss : ∀ e : ℕ, 2 ≤ e → ∀ d, offers (records g q) d = true →
      d + outside ≠ 2 ^ e := by
    intro e he d hd eq
    simp only [offers, List.any_eq_true, beq_iff_eq] at hd
    obtain ⟨⟨_,b⟩,mem,rfl⟩ := hd
    have long : 3 ≤ 2 ^ e := le_trans (show 3 ≤ 2^2 by decide)
      (Nat.pow_le_pow_right (by decide) he)
    obtain ⟨a,w,hw,len,_⟩ := real _ b mem (eq.symm ▸ long)
    exact hf ⟨e,a,w,he,hw,len.trans eq⟩
  obtain ⟨hk,mem,eq⟩ := forcedShift ok used pos simple power total (miss k power)
    (miss 3 (by decide) 6)
  obtain ⟨a,w,hw,len,hit⟩ := real _ true mem (by omega)
  exact ⟨hk,a,w,hw,len.trans eq,hit rfl⟩

theorem realizes_one (M : Model g G f) {a b : ℕ} {ban : Option ℕ}
    (start : active g a) {p : G.Walk (f b) (f a)} (hp : p.IsPath)
    (off : ∀ i, active g i → ban ≠ some i → f i ∈ p.support → f i = f b ∨ f i = f a) :
    Realizes G (f 1) g (.one a b ban) p.length := by
  intro n flag mem long
  obtain ⟨l, hl, eq⟩ := List.mem_map.mp mem
  simp only [Prod.mk.injEq] at eq
  obtain ⟨rfl,rfl⟩ := eq
  obtain ⟨⟨u,hu,su⟩,inside⟩ := paths_sound M start hl
  have len := u.length_support
  rw [su, List.length_map] at len
  have cyc := Erdos64.isCycle_of_disjoint_paths hu hp (by omega) (by
    rintro ⟨z,hb,ha,hz,hp'⟩
    rw [su] at hz
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hz
    exact (off i (inside i hi).1 (inside i hi).2 hp').elim hb ha)
  refine ⟨_,_,cyc,?_,?_⟩
  · rw [Walk.length_append, Walk.length_reverse]
    omega
  · intro hit
    rw [Walk.mem_support_append_iff, su]
    exact Or.inl (List.mem_map.mpr ⟨1,List.contains_iff_mem.mp hit,rfl⟩)

private theorem length_pos {a b : V} (p : G.Walk a b) (hne : a ≠ b) : 0 < p.length := by
  by_contra! h
  have e := p.getVert_length
  rw [show p.length = 0 by omega, p.getVert_zero] at e
  exact hne e

/-- Two local paths can meet the two exterior paths in either order
at the last two contacts. Both local paths must be vertex-disjoint. -/
theorem realizes_two (M : Model g G f) {a b c d : ℕ} {r s : V}
    (start : active g a) (start' : active g c) (ab : f b ≠ f a) (cd : f d ≠ f c)
    (ends : (r = f d ∧ s = f c) ∨ (r = f c ∧ s = f d))
    {p : G.Walk (f b) r} {q : G.Walk (f a) s} (hp : p.IsPath) (hq : q.IsPath)
    (sep : p.support.Disjoint q.support)
    (offp : ∀ i, active g i → f i ∈ p.support → f i = f b ∨ f i = r)
    (offq : ∀ i, active g i → f i ∈ q.support → f i = f a ∨ f i = s) :
    Realizes G (f 1) g (.two a b c d) (p.length + q.length) := by
  intro n flag mem _
  obtain ⟨l,hl,mem'⟩ := List.mem_flatMap.mp mem
  obtain ⟨t,ht,eq⟩ := List.mem_filterMap.mp mem'
  split at eq
  · contradiction
  rename_i dis
  simp only [Option.some.injEq, Prod.mk.injEq] at eq
  obtain ⟨rfl,rfl⟩ := eq
  obtain ⟨⟨u,hu,su⟩,iu⟩ := paths_sound M start hl
  obtain ⟨⟨v,hv,sv⟩,iv⟩ := paths_sound M start' ht
  have len := u.length_support
  have len' := v.length_support
  rw [su, List.length_map] at len
  rw [sv, List.length_map] at len'
  have orient : ∃ y : G.Walk r s, y.IsPath ∧ 0 < y.length ∧ y.length = v.length ∧
      ∀ z, z ∈ y.support ↔ z ∈ t.map f := by
    rcases ends with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
    · exact ⟨v,hv,length_pos v cd,rfl,fun _ => by rw [sv]⟩
    · exact ⟨v.reverse,hv.reverse,length_pos _ cd.symm,v.length_reverse,
        fun _ => by rw [Walk.support_reverse, List.mem_reverse, sv]⟩
  obtain ⟨y,hy,ly,yl,sy⟩ := orient
  have disjoint : u.support.Disjoint y.support := by
    intro z zu zy
    rw [su] at zu
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp zu
    obtain ⟨j,hj,eq⟩ := List.mem_map.mp ((sy _).mp zy)
    obtain rfl := M.inj j i (iv j hj).1 (iu i hi).1 eq
    exact dis (List.any_eq_true.mpr ⟨_,hi,List.contains_iff_mem.mpr hj⟩)
  let vertices := u.support ++ y.support
  have covers : ∀ z ∈ vertices, ∃ i, active g i ∧ f i = z := by
    intro z hz
    rcases List.mem_append.mp hz with zu | zy
    · rw [su] at zu
      obtain ⟨i,hi,eq⟩ := List.mem_map.mp zu
      exact ⟨i,(iu i hi).1,eq⟩
    · obtain ⟨i,hi,eq⟩ := List.mem_map.mp ((sy _).mp zy)
      exact ⟨i,(iv i hi).1,eq⟩
  obtain ⟨w,hw,lw,sw⟩ := Erdos64.close_intervals vertices hu hy (length_pos u ab) ly
    hp hq sep (by
      intro z hz member
      obtain ⟨i,hi,rfl⟩ := covers z member
      exact offp i hi hz) (by
      intro z hz member
      obtain ⟨i,hi,rfl⟩ := covers z member
      exact offq i hi hz)
    disjoint (fun _ hz => List.mem_append_left _ hz) (fun _ hz => List.mem_append_right _ hz)
  refine ⟨_,w,hw,by omega,?_⟩
  intro hit
  rw [sw, su, sy]
  simp only [Bool.or_eq_true, List.contains_iff_mem] at hit
  rcases hit with first | second
  · exact .inr (.inr (.inl (List.mem_map.mpr ⟨1,first,rfl⟩)))
  · exact .inr (.inr (.inr (List.mem_map.mpr ⟨1,second,rfl⟩)))

end OzzyTerminal
