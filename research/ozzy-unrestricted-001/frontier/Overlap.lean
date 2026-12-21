import ControlTheta16

/-! A different base path may be selected at each source sheet. Only
the selected partial matchings are used. They need no common extension. -/
namespace Erdos64.Overlap
open ControlTheta16

variable {V : Type} {B : SimpleGraph V} {d k : ℕ}

structure Pair (B : SimpleGraph V) where
  root : Fin 2 → V
  arm : Bool → Fin 3 → ℕ → V
  good : ∀ b, FiniteThetaCertificate B 16 root (arm b)
  joint : ∀ b c e f (i j : Fin 17),
    0 < i.val → i.val < 16 → 0 < j.val → j.val < 16 →
    arm b e i.val = arm c f j.val → e = f ∧ i = j ∧
    ((∀ t : Fin 17, t ≤ i → arm b e t.val = arm c f t.val) ∨
     (∀ t : Fin 17, i ≤ t → arm b e t.val = arm c f t.val))

def paths : List (List (Fin 106)) := [
  [0,97,98,94,95,96,93,3,72,76,73,75,65,69,70,71,2],
  [0,99,104,105,101,102,100,1,17,16,18,13,15,6,10,7,2],
  [0,24,34,36,31,33,25,28,21,51,56,55,20,64,67,68,2],
  [0,24,29,30,26,27,25,28,21,51,56,55,20,64,67,68,2]]

def arm (b : Bool) (e : Fin 3) (i : ℕ) : Fin 106 :=
  (paths.getD (if b && e == 2 then 3 else e.val) []).getD i 0

set_option synthInstance.maxSize 2048 in
set_option maxHeartbeats 16000000 in
def examplePair : Pair base where
  root := branch
  arm := arm
  good := by
    intro b
    cases b <;> constructor <;> decide
  joint := by
    intro b c
    cases b <;> cases c <;> decide

/-- Selected sheets in the two fibers, and a path choice for each
selected left sheet and each color. Only the endpoint equations are needed. -/
structure Selection (U : Pair B) (C : PermutationCover B (Fin d)) (T : ThetaCover.Labels k) where
  l : Fin k ↪ Fin d
  r : Fin k ↪ Fin d
  pick : Fin 3 → Fin k → Bool
  lands : ∀ e s, C.along (U.arm (pick e s) e) 16 (l s) = r (T e s)

private theorem prefix_eq (C : PermutationCover B (Fin d)) (p q : ℕ → V)
    (n : ℕ) (h : ∀ j, j ≤ n → p j = q j) (s : Fin d) :
    C.along p n s = C.along q n s := by
  induction n with
  | zero => rfl
  | succ i ih =>
    rw [C.along_succ_apply, C.along_succ_apply, h i (by omega), h (i+1) (by omega),
      ih (fun j hj => h j (by omega))]

private theorem suffix_eq (C : PermutationCover B (Fin d)) (p q : ℕ → V)
    (n i : ℕ) (hi : i ≤ n) (h : ∀ j, i ≤ j → j ≤ n → p j = q j) (s t : Fin d)
    (same : C.along p i s = C.along q i t) : C.along p n s = C.along q n t := by
  induction n, hi using Nat.le_induction with
  | base => exact same
  | succ j hj ih =>
    rw [C.along_succ_apply, C.along_succ_apply, h j hj (by omega),
      h (j+1) (by omega) (by omega), ih (fun a ha hb => h a ha (by omega))]

namespace Selection
variable {U : Pair B} {C : PermutationCover B (Fin d)} {T : ThetaCover.Labels k}
abbrev Tips (k : ℕ) := Fin 2 × Fin k

def raw (S : Selection U C T) (e : Fin 3) (s : Fin k) (i : ℕ) : V × Fin d :=
  C.liftPath (U.arm (S.pick e s) e) (S.l s) i

/-- Sharing a physical interior point forces the very same selected edge.
At a common suffix compare images, at a common prefix compare sources. -/
theorem unique (S : Selection U C T) (e f : Fin 3) (s t : Fin k) (i j : ℕ)
    (hi : 0 < i) (hi' : i < 16) (hj : 0 < j) (hj' : j < 16)
    (eq : S.raw e s i = S.raw f t j) : e = f ∧ s = t := by
  obtain ⟨hef,hij,common⟩ := U.joint (S.pick e s) (S.pick f t) e f
    ⟨i, by omega⟩ ⟨j, by omega⟩ hi hi' hj hj' (congrArg Prod.fst eq)
  have hpos : i = j := congrArg Fin.val hij
  subst f
  subst j
  refine ⟨rfl, ?_⟩
  have hsheet : C.along (U.arm (S.pick e s) e) i (S.l s) =
      C.along (U.arm (S.pick e t) e) i (S.l t) := congrArg Prod.snd eq
  rcases common with h | h
  · apply S.l.injective
    apply (C.along (U.arm (S.pick e t) e) i).injective
    exact (prefix_eq C _ _ i (fun a ha => h ⟨a, by omega⟩ ha) (S.l s)).symm.trans hsheet
  · apply (T e).injective
    apply S.r.injective
    rw [← S.lands, ← S.lands]
    exact suffix_eq C _ _ 16 i (by omega) (fun a ha hb => h ⟨a, by omega⟩ ha)
      (S.l s) (S.l t) hsheet

def tip (S : Selection U C T) (v : Tips k) : V × Fin d :=
  (U.root v.1, if v.1 = 0 then S.l v.2 else S.r v.2)

theorem tip_inj (S : Selection U C T) : Function.Injective S.tip := by
  rintro ⟨a,s⟩ ⟨b,t⟩ h
  have he : a = b := (U.good false).branch_injective (congrArg Prod.fst h)
  subst b
  have hh := congrArg Prod.snd h
  fin_cases a <;> simp [tip] at hh <;> simp [hh]

def src (T : ThetaCover.Labels k) (e : Fin 3) (v : Tips k) :=
  if v.1 = 0 then v.2 else (T e).symm v.2

def pos (v : Tips k) (i : ℕ) := if v.1 = 0 then i else 16-i

def edge (S : Selection U C T) (e : Fin 3) (v : Tips k) (i : ℕ) :=
  S.raw e (src T e v) (pos v i)

theorem start (S : Selection U C T) (e : Fin 3) (v : Tips k) :
    S.edge e v 0 = S.tip v := by
  rcases v with ⟨a,s⟩
  fin_cases a <;> simp [edge, raw, src, pos, tip, PermutationCover.liftPath,
    (U.good _).start, (U.good _).finish, S.lands]

theorem finish (S : Selection U C T) (e : Fin 3) (v : Tips k) :
    S.edge e v 16 = S.tip (ThetaCover.step T e v) := by
  rcases v with ⟨a,s⟩
  fin_cases a <;> simp [edge, raw, src, pos, tip, PermutationCover.liftPath,
    (U.good _).start, (U.good _).finish, S.lands]

theorem adj (S : Selection U C T) (e : Fin 3) (v : Tips k) (i : ℕ) (hi : i < 16) :
    C.graph.Adj (S.edge e v i) (S.edge e v (i+1)) := by
  let t := src T e v
  have step (j : ℕ) (hj : j < 16) : C.graph.Adj (S.raw e t j) (S.raw e t (j+1)) :=
    C.liftPath_adj _ _ _ ((U.good (S.pick e t)).path_adj e ⟨j,hj⟩)
  by_cases hv : v.1 = 0
  · simpa only [edge, pos, ite_eq_left hv] using step i hi
  · have back := (step (16-(i+1)) (by omega)).symm
    rw [show 16-(i+1)+1 = 16-i by omega] at back
    simpa only [edge, pos, ite_eq_right hv] using back

theorem inj (S : Selection U C T) (e : Fin 3) (v : Tips k) {i j : ℕ}
    (hi : i ≤ 16) (hj : j ≤ 16) (h : S.edge e v i = S.edge e v j) : i = j := by
  have he := (U.good (S.pick e (src T e v))).toUniform.path_inj e (pos v i) (pos v j)
    (by unfold pos; split <;> omega)
    (by unfold pos; split <;> omega) (congrArg Prod.fst h)
  unfold pos at he
  split at he <;> omega

theorem inner (v : Tips k) (i : ℕ) (hi : 0 < i) (hl : i < 16) :
    0 < pos v i ∧ pos v i < 16 := by unfold pos; split <;> omega

theorem avoids (S : Selection U C T) (e : Fin 3) (v w : Tips k)
    (i : ℕ) (hi : 0 < i) (hl : i < 16) : S.edge e v i ≠ S.tip w := by
  have hp := inner v i hi hl
  exact fun h => (U.good (S.pick e (src T e v))).toUniform.interior_avoids
    e (pos v i) hp.1 hp.2 w.1 (congrArg Prod.fst h)

theorem meet (S : Selection U C T) (e f : Fin 3) (v w : Tips k) (i j : ℕ)
    (hi : 0 < i) (hi' : i < 16) (hj : 0 < j) (hj' : j < 16)
    (h : S.edge e v i = S.edge f w j) :
    e = f ∧ src T e v = src T f w :=
  S.unique e f _ _ _ _ (inner v i hi hi').1 (inner v i hi hi').2
    (inner w j hj hj').1 (inner w j hj hj').2 h

theorem endpoints (T : ThetaCover.Labels k) (e : Fin 3) (v w : Tips k)
    (h : src T e v = src T e w) :
    (v = w ∧ ThetaCover.step T e v = ThetaCover.step T e w) ∨
    (v = ThetaCover.step T e w ∧ ThetaCover.step T e v = w) := by
  rcases v with ⟨a,s⟩
  rcases w with ⟨b,t⟩
  fin_cases a <;> fin_cases b <;> simp [src] at h
  · subst t
    exact Or.inl ⟨rfl,rfl⟩
  · right
    simp [ThetaCover.step,h]
  · right
    simp [ThetaCover.step,← h]
  · subst t
    exact Or.inl ⟨rfl,rfl⟩

def ring (S : Selection U C T) (m : ℕ) (vertex : ℕ → Tips k) (color : ℕ → Fin 3)
    (distinct : ∀ i j, i < m → j < m → vertex i = vertex j → i = j)
    (follow : ∀ i, i < m → ThetaCover.step T (color i) (vertex i) = vertex ((i+1)%m))
    (once : ∀ i j, i < m → j < m → color i = color j →
      src T (color i) (vertex i) = src T (color j) (vertex j) → i = j) :
    UniformPathRing C.graph.Adj m 16 where
  length_pos := by decide
  branch i := S.tip (vertex i)
  branch_injective := fun hi hj h => distinct _ _ hi hj (S.tip_inj h)
  path i := S.edge (color i) (vertex i)
  start := fun _ _ => S.start _ _
  finish := by
    intro i hi
    rw [S.finish, follow i hi]
  adjacent := fun _ _ j hj => S.adj _ _ j hj
  path_injective := fun _ _ {_ _} hi hj h => S.inj _ _ hi hj h
  interior_avoids_branch := fun _ _ _ hi hj _ _ => S.avoids _ _ _ _ hi hj
  interiors_disjoint := by
    intro i hi j hj hne a ha ha' b hb hb' h
    obtain ⟨same,source⟩ := S.meet _ _ _ _ a b ha ha' hb hb' h
    exact hne (once i j hi hj same source)

theorem lift (S : Selection U C T) {m : ℕ}
    (Q : CycleSequence (ThetaCover.graph T).Adj m) :
    ∃ (v : V × Fin d) (p : C.graph.Walk v v), p.IsCycle ∧ p.length = m*16 := by
  let color : ℕ → Fin 3 := fun i =>
    if hi : i < m then ThetaCover.chooseEdge T (Q.adjacent i hi) else 0
  have step (i : ℕ) (hi : i < m) :
      ThetaCover.step T (color i) (Q.vertex i) = Q.vertex ((i+1)%m) := by
    simp only [color, dite_eq_left hi]
    exact ThetaCover.chooseEdge_spec _ _
  refine (S.ring m Q.vertex color (fun _ _ hi hj => Q.vertex_injective hi hj) step ?_).exists_isCycle
    (by have := Q.length_ge; omega)
  intro i j hi hj he hsource
  have front := step i hi
  rw [he] at hsource front
  have h := endpoints T (color j) (Q.vertex i) (Q.vertex j) hsource
  rw [front, step j hj] at h
  exact Q.edge_index_unique hi hj h

theorem parallel (S : Selection U C T) (h : ¬ ThetaCover.Separated T) :
    ∃ (v : V × Fin d) (p : C.graph.Walk v v), p.IsCycle ∧ p.length = 32 := by
  obtain ⟨s, a, b, hab, collision⟩ := ThetaCover.collision_of_not_separated T h
  let vertex : ℕ → Tips k := fun n => if n = 0 then (0,s) else (1,T a s)
  let color : ℕ → Fin 3 := fun n => if n = 0 then a else b
  refine (S.ring 2 vertex color ?_ ?_ ?_).exists_isCycle (by decide)
  · intro i j hi hj eq
    interval_cases i <;> interval_cases j <;> simp_all [vertex]
  · intro i hi
    interval_cases i <;> simp [vertex,color,ThetaCover.step,collision]
  · intro i j hi hj he _
    interval_cases i <;> interval_cases j <;> simp_all [color]

/-- A partial cubic matching on at most 39 sheets already suffices,
irrespective of the size d of the entire cover. -/
theorem obstructs (S : Selection U C T) (finite : Bound 78 16)
    (lo : 1 ≤ k) (hi : k ≤ 39) : Target C.graph 256 := by
  classical
  by_cases sep : ThetaCover.Separated T
  · have bip : ∀ u v, (ThetaCover.graph T).Adj u v → u.1 ≠ v.1 := by
      rintro ⟨a, s⟩ v ⟨e,rfl⟩
      fin_cases a <;> simp
    obtain ⟨_, p, hp, hlen, i, pow⟩ :=
      finite lo (by omega) (ThetaCover.graph T) (ThetaCover.degree_eq_three T sep) bip
    obtain ⟨w,q,hq,heq⟩ := S.lift (CycleSequence.ofWalk p hp)
    refine ⟨w,q,hq,by omega,i+4,?_⟩
    rw [heq,pow,pow_add]
    rfl
  · obtain ⟨w,q,hq,heq⟩ := S.parallel sep
    exact ⟨w,q,hq,by omega,5,heq⟩
end Selection

#print axioms examplePair
#print axioms Selection.unique
#print axioms Selection.lift
#print axioms Selection.parallel
#print axioms Selection.obstructs
end Erdos64.Overlap
