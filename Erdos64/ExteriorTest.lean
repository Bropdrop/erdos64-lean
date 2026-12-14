module

public import Erdos64.TerminalEdge
public import Erdos64.PathIntersection

/-!
# Simultaneous exterior tests on a three-link cut

For region numbers 0 through 6 the regions are respectively the singleton,
triangle, original 7, original 15, K, A and B. The ports and the three pairs
are both indexed by `Fin 3`. Pair `i` *omits* port `i`, so its ends are
`i + 1` and `i + 2` modulo three. The assignment parameter is the position
of the distinguished port. This exhausts the permutations because the other
two ports have identical roles. All passage sizes count vertices.

The combinatorial test is independent of how exterior constraints arise.
The crossing theorem proves its connection to actual simple cycles for any
graph realizing the specified passage table. We do not assume that different
exterior witnesses are disjoint, or that they avoid the unused third end.
-/

@[expose] public section
namespace Erdos64

/-- Passage sizes with distinguished port assigned to position `h`. -/
def regionCount (r : Fin 7) (h i : Fin 3) (d : ℕ) : Prop :=
  if r = 0 then d = 1
  else if r = 1 then 2 ≤ d ∧ d ≤ 3
  else if r = 2 then (4 ≤ d ∧ d ≤ 7) ∨ (i ≠ h ∧ d = 3)
  else if r = 3 then (6 ≤ d ∧ d ≤ 15) ∨ (i ≠ h ∧ 4 ≤ d ∧ d ≤ 5)
  else if r = 4 then 3 ≤ d ∧ d ≤ 7
  else if r = 5 then 3 ≤ d ∧ d ≤ 8
  else (4 ≤ d ∧ d ≤ 8) ∨ (i = h ∧ d = 3)

/-- One fixed assignment is defeated by at least one witness. -/
def exteriorBlocked (M : Fin 3 → ℕ → Prop) (r : Fin 7) (h : Fin 3) : Prop :=
  ∃ i d, regionCount r h i d ∧ M i d

def exteriorMeets (M : Fin 3 → ℕ → Prop) (l u : ℕ) : Prop :=
  ∃ i d, (l ≤ d ∧ d ≤ u) ∧ M i d

/-- Two distinct pairs meet a given interval, possibly at different sizes. -/
def exteriorTwo (M : Fin 3 → ℕ → Prop) (l u : ℕ) : Prop :=
  ∃ i j, i ≠ j ∧ (∃ d, (l ≤ d ∧ d ≤ u) ∧ M i d) ∧
                    (∃ d, (l ≤ d ∧ d ≤ u) ∧ M j d)

private theorem two_hits (M : Fin 3 → ℕ → Prop) (a b c d : ℕ) :
    (∀ h : Fin 3, ∃ i t, ((a ≤ t ∧ t ≤ b) ∨ (i ≠ h ∧ c ≤ t ∧ t ≤ d)) ∧ M i t) ↔
      exteriorMeets M a b ∨ exteriorTwo M c d := by
  constructor
  · intro H
    by_cases hc : exteriorMeets M a b
    · exact .inl hc
    have hit (h : Fin 3) : ∃ i, i ≠ h ∧ ∃ t, (c ≤ t ∧ t ≤ d) ∧ M i t := by
      obtain ⟨i,t,ht,hm⟩ := H h
      obtain ⟨hne,hr⟩ := ht.resolve_left (fun e => hc ⟨i,t,e,hm⟩)
      exact ⟨i,hne,t,hr,hm⟩
    obtain ⟨i,_,hi⟩ := hit 0
    obtain ⟨j,hj,hj'⟩ := hit i
    exact .inr ⟨j,i,hj,hj',hi⟩
  · rintro (⟨i,t,ht,hm⟩ | ⟨i,j,hn,⟨t,ht,hm⟩,⟨s,hs,hk⟩⟩) h
    · exact ⟨i,t,.inl ht,hm⟩
    · by_cases hi : i = h
      · exact ⟨j,s,.inr ⟨hi ▸ hn.symm,hs⟩,hk⟩
      · exact ⟨i,t,.inr ⟨hi,ht⟩,hm⟩

/-- All assignments are blocked exactly under the following seven tests. -/
theorem exterior_test (M : Fin 3 → ℕ → Prop) :
    ((∀ h, exteriorBlocked M 0 h) ↔ ∃ i, M i 1) ∧
    ((∀ h, exteriorBlocked M 1 h) ↔ exteriorMeets M 2 3) ∧
    ((∀ h, exteriorBlocked M 2 h) ↔ exteriorMeets M 4 7 ∨ exteriorTwo M 3 3) ∧
    ((∀ h, exteriorBlocked M 3 h) ↔ exteriorMeets M 6 15 ∨ exteriorTwo M 4 5) ∧
    ((∀ h, exteriorBlocked M 4 h) ↔ exteriorMeets M 3 7) ∧
    ((∀ h, exteriorBlocked M 5 h) ↔ exteriorMeets M 3 8) ∧
    ((∀ h, exteriorBlocked M 6 h) ↔ exteriorMeets M 4 8 ∨ ∀ i, M i 3) := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩
  · simp [exteriorBlocked,regionCount]
  · exact ⟨fun h => h 0, fun h _ => h⟩
  · have point (t : ℕ) : 3 ≤ t ∧ t ≤ 3 ↔ t = 3 := by omega
    have ht := two_hits M 4 7 3 3
    simp only [point] at ht
    exact ht
  · exact two_hits M 6 15 4 5
  · exact ⟨fun h => h 0, fun h _ => h⟩
  · exact ⟨fun h => h 0, fun h _ => h⟩
  · constructor
    · intro H
      by_cases hc : exteriorMeets M 4 8
      · exact .inl hc
      right
      intro h
      obtain ⟨i,d,hd,hm⟩ := H h
      change (4 ≤ d ∧ d ≤ 8) ∨ (i = h ∧ d = 3) at hd
      obtain ⟨rfl,rfl⟩ := hd.resolve_left (fun e => hc ⟨i,d,e,hm⟩)
      exact hm
    · rintro (⟨i,d,hd,hm⟩ | ha) h
      · exact ⟨i,d,.inl hd,hm⟩
      · exact ⟨h,3,.inr ⟨rfl,rfl⟩,ha h⟩

open SimpleGraph
variable {V : Type} {G : SimpleGraph V}

/-- The exterior is the false side. `P` can be any set of target lengths. -/
def exteriorForbidden (G : SimpleGraph V) (side : V → Bool) (b : Fin 3 → V)
    (active : Fin 3 → Prop) (P : Set ℕ) (i : Fin 3) (d : ℕ) : Prop :=
  active (i+1) ∧ active (i+2) ∧ 1 ≤ d ∧ d ≤ 15 ∧
    ∃ q : G.Walk (b (i+1)) (b (i+2)), q.IsPath ∧
      (∀ x ∈ q.support, side x = false) ∧ q.length + 1 + d ∈ P

private theorem first_entry {x y : V} (side : V → Bool) (w : G.Walk x y)
    (hx : side x = false) (hy : side y = true) :
    ∃ (u v : V) (e : G.Adj u v) (q : G.Walk x u) (r : G.Walk v y),
      side u = false ∧ side v = true ∧ (∀ z ∈ q.support, side z = false) ∧
      w = q.append (.cons e r) := by
  induction w with
  | nil => simp [hx] at hy
  | @cons x a y e w ih =>
    cases ha : side a
    · obtain ⟨u,v,f,q,r,hu,hv,hq,rfl⟩ := ih ha hy
      exact ⟨u,v,f,.cons e q,r,hu,hv,by simpa [hx] using hq,rfl⟩
    · exact ⟨x,a,e,.nil,w,hx,ha,by simpa using hx,rfl⟩

/-- A trail returning to its own shore cannot use just one available link. -/
private theorem stays_inside {x y : V} (side : V → Bool) (w : G.Walk x y)
    (hw : w.IsTrail) (hx : side x = true) (hy : side y = true)
    (one : ∀ u v u' v', s(u,v) ∈ w.edges → s(u',v') ∈ w.edges →
      side u ≠ side v → side u' ≠ side v' → s(u,v) = s(u',v')) :
    ∀ z ∈ w.support, side z = true := by
  induction w with
  | nil => simpa using hx
  | @cons x a y e w ih =>
    rw [Walk.isTrail_def, Walk.edges_cons, List.nodup_cons] at hw
    cases ha : side a
    · obtain ⟨u,v,f,q,r,hu,hv,_,rfl⟩ := first_entry side w ha hy
      have hm : s(u,v) ∈ (q.append (.cons f r)).edges := by simp
      have he := one x a u v (by simp) (by simp)
        (by rw [hx,ha]; decide) (by rw [hu,hv]; decide)
      exact (hw.1 (he.symm ▸ hm)).elim
    · have h := ih ((Walk.isTrail_def _).mpr hw.2) ha hy (by
        intro u v u' v' h h'
        exact one u v u' v' (by simp [h]) (by simp [h']))
      simpa [hx] using h

private theorem extract_links (side : V → Bool) (b a : Fin 3 → V)
    (active : Fin 3 → Prop) (ext : ∀ i, side (b i) = false)
    (ins : ∀ i, side (a i) = true)
    (only : ∀ x y, G.Adj x y → side x = false → side y = true →
      ∃ i, active i ∧ x = b i ∧ y = a i)
    {u : V} {p : G.Walk u u} (hp : p.IsCycle)
    (cross : ∃ x y, s(x,y) ∈ p.edges ∧ side x ≠ side y) :
    ∃ (i : Fin 3) (q : G.Walk (b (i+1)) (b (i+2))) (r : G.Walk (a (i+1)) (a (i+2))),
      active (i+1) ∧ active (i+2) ∧
      q.IsPath ∧ (∀ x ∈ q.support, side x = false) ∧
      r.IsPath ∧ (∀ x ∈ r.support, side x = true) ∧
      q.length + 1 + (r.length + 1) = p.length := by
  have listed {x y : V} (he : G.Adj x y) (hn : side x ≠ side y) :
      ∃ i, active i ∧ s(x,y) = s(b i,a i) := by
    cases hx : side x <;> cases hy : side y
    · exact (hn (hx.trans hy.symm)).elim
    · obtain ⟨i,hi,rfl,rfl⟩ := only _ _ he hx hy
      exact ⟨i,hi,rfl⟩
    · obtain ⟨i,hi,rfl,rfl⟩ := only _ _ he.symm hy hx
      exact ⟨i,hi,Sym2.eq_swap⟩
    · exact (hn (hx.trans hy.symm)).elim
  obtain ⟨x,y,hxy,hn⟩ := cross
  obtain ⟨i,hi,he⟩ := listed (p.adj_of_mem_edges hxy) hn
  rw [he] at hxy
  obtain ⟨w,hw,hl,he'⟩ := TerminalEdge.open_edge hp hxy
  obtain ⟨u,v,e,q,r,hu,hv,hq,rfl⟩ := first_entry side w (ext i) (ins i)
  obtain ⟨j,hj,rfl,rfl⟩ := only _ _ e hu hv
  rw [Walk.edges_append, Walk.edges_cons, List.mem_append, List.mem_cons, not_or, not_or] at he'
  have hn' : i ≠ j := fun h => he'.2.1 (by rw [h])
  have ht := hw.isTrail.edges_nodup
  rw [Walk.edges_append, Walk.edges_cons, List.nodup_append', List.nodup_cons] at ht
  have hr := stays_inside side r hw.of_append_right.of_cons.isTrail (ins j) (ins i) (by
    intro u v u' v' huv huv' h h'
    have remaining {z t : V} (hm : s(z,t) ∈ r.edges) (hne : side z ≠ side t) :
        ∃ k, k ≠ i ∧ k ≠ j ∧ s(z,t) = s(b k,a k) := by
      obtain ⟨k,_,hk⟩ := listed (r.adj_of_mem_edges hm) hne
      rw [hk] at hm
      exact ⟨k, fun e => he'.2.2 (e ▸ hm), fun e => ht.2.1.1 (e ▸ hm), hk⟩
    obtain ⟨k,hki,hkj,hk⟩ := remaining huv h
    obtain ⟨l,hli,hlj,hll⟩ := remaining huv' h'
    have hkl : k = l := by omega
    rw [hk,hll,hkl])
  have orient : ∀ i j : Fin 3, i ≠ j → ∃ k, (i = k+1 ∧ j = k+2) ∨
      (j = k+1 ∧ i = k+2) := by decide
  rw [Walk.length_append, Walk.length_cons] at hl
  obtain ⟨k,⟨rfl,rfl⟩ | ⟨rfl,rfl⟩⟩ := orient i j hn'
  · exact ⟨k,q,r.reverse,hi,hj,hw.of_append_left,hq,hw.of_append_right.of_cons.reverse,
      by simpa using hr,by rw [Walk.length_reverse]; omega⟩
  · exact ⟨k,q.reverse,r,hj,hi,hw.of_append_left.reverse,by simpa using hq,
      hw.of_append_right.of_cons,hr,by rw [Walk.length_reverse]; omega⟩

private theorem size_of_count {r : Fin 7} {h i : Fin 3} {d : ℕ}
    (hc : regionCount r h i d) : 1 ≤ d ∧ d ≤ 15 := by
  unfold regionCount at hc
  split_ifs at hc <;> omega

private theorem close_passage (G : SimpleGraph V) (side : V → Bool) (b a : Fin 3 → V)
    (active : Fin 3 → Prop) (P : Set ℕ) (r : Fin 7) (h : Fin 3)
    (ext : ∀ i, side (b i) = false)
    (inj : Function.Injective b)
    (link : ∀ i, active i → G.Adj (b i) (a i))
    (table : ∀ i, active (i+1) → active (i+2) → ∀ d,
      regionCount r h i d → ∃ t : G.Walk (a (i+1)) (a (i+2)),
        t.IsPath ∧ (∀ x ∈ t.support, side x = true) ∧ t.length + 1 = d) :
    exteriorBlocked (exteriorForbidden G side b active P) r h →
      ∃ (u : V) (p : G.Walk u u), p.IsCycle ∧ p.length ∈ P ∧
        ∃ x y, s(x,y) ∈ p.edges ∧ side x ≠ side y := by
  rintro ⟨i,d,hd,hi,hj,_,_,q,hq,hout,hP⟩
  obtain ⟨t,ht,hinside,rfl⟩ := table i hi hj d hd
  let w : G.Walk (b (i+1)) (b (i+2)) :=
    .cons (link _ hi) (t.concat (link _ hj).symm)
  have hne : b (i+1) ≠ b (i+2) :=
    inj.ne ((show ∀ i : Fin 3, i+1 ≠ i+2 by decide) i)
  have hlen : q.length ≠ 0 := fun hn => hne (Walk.eq_of_length_eq_zero hn)
  have hsup : w.support = b (i+1) :: (t.support ++ [b (i+2)]) := by simp [w]
  have sep (x : V) (hx : side x = false) : x ∉ t.support :=
    fun hm => Bool.false_ne_true (hx.symm.trans (hinside _ hm))
  have hw : w.IsPath := by
    rw [Walk.isPath_def, hsup, List.nodup_cons, List.nodup_append_comm]
    simp [sep _ (ext _), hne, ht.support_nodup]
  refine ⟨_,q.append w.reverse, isCycle_of_disjoint_paths hq hw ?_ ?_, ?_,
    b (i+1),a (i+1), ?_,by rw [ext,hinside _ t.start_mem_support]; decide⟩
  · simp [w]; omega
  · rintro ⟨x,h₁,h₂,hx,hwx⟩
    simp [hsup,h₁,h₂,sep _ (hout x hx)] at hwx
  · have eq : (q.append w.reverse).length = q.length + 1 + (t.length + 1) := by
      simp [w]; omega
    rwa [eq]
  · simp [w]

/-- A blocked assignment is equivalent to a simple target cycle using
the cut. Only the exterior ends need to be distinct. In particular the
singleton shore may use the same interior endpoint for all three links.
No hypothesis about target cycles confined to a single shore is needed. -/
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
  constructor
  · exact close_passage G side b a active P r h ext inj link
      (fun i hi hj d => (table i hi hj d).mp)
  · rintro ⟨u,p,hp,hP,he⟩
    obtain ⟨i,q,t,hi,hj,hq,hout,ht,hin,hl⟩ :=
      extract_links side b a active ext ins only hp he
    have hc := (table i hi hj _).mpr ⟨t,ht,hin,rfl⟩
    obtain ⟨hlow,hhigh⟩ := size_of_count hc
    exact ⟨i,_,hc,hi,hj,hlow,hhigh,q,hq,hout,hl.symm ▸ hP⟩

/-- A safe assignment for K or A also gives a safe assignment for every
placement of the original 7. This uses inclusion of complete spectra. -/
theorem exterior_domination (M : Fin 3 → ℕ → Prop) (h : Fin 3)
    (safe : ¬ exteriorBlocked M 4 h ∨ ¬ exteriorBlocked M 5 h) :
    ∀ j, ¬ exteriorBlocked M 2 j := by
  rintro j ⟨i,d,hd,hm⟩
  change (4 ≤ d ∧ d ≤ 7) ∨ (i ≠ j ∧ d = 3) at hd
  have hl : 3 ≤ d ∧ d ≤ 7 := by omega
  exact safe.elim (fun h => h ⟨i,d,hl,hm⟩)
    (fun h => h ⟨i,d,show 3 ≤ d ∧ d ≤ 8 by omega,hm⟩)

/-- With only one active pair, all four required sizes must be witnessed
at that very pair. The powers giving the witnesses need not coincide. -/
theorem exterior_single_pair (M : Fin 3 → ℕ → Prop) (i : Fin 3)
    (single : ∀ j d, M j d → j = i)
    (blocked : ∀ r : Fin 7, r.val < 4 → ∀ h, exteriorBlocked M r h) :
    M i 1 ∧ (∃ d, (2 ≤ d ∧ d ≤ 3) ∧ M i d) ∧
    (∃ d, (4 ≤ d ∧ d ≤ 7) ∧ M i d) ∧
    (∃ d, (6 ≤ d ∧ d ≤ 15) ∧ M i d) := by
  have hit (r : Fin 7) (hr : r.val < 4) : ∃ d, regionCount r i i d ∧ M i d := by
    obtain ⟨j,d,hd,hm⟩ := blocked r hr i
    exact ⟨d,single j d hm ▸ hd,single j d hm ▸ hm⟩
  obtain ⟨a,ha,ha'⟩ := hit 0 (by decide)
  obtain ⟨c,hc,hc'⟩ := hit 2 (by decide)
  obtain ⟨d,hd,hd'⟩ := hit 3 (by decide)
  change a = 1 at ha
  change (4 ≤ c ∧ c ≤ 7) ∨ (i ≠ i ∧ c = 3) at hc
  change (6 ≤ d ∧ d ≤ 15) ∨ (i ≠ i ∧ 4 ≤ d ∧ d ≤ 5) at hd
  exact ⟨ha ▸ ha',hit 1 (by decide),⟨c,hc.resolve_right (fun h => h.1 rfl),hc'⟩,
    ⟨d,hd.resolve_right (fun h => h.1 rfl),hd'⟩⟩

/-- If region B with its distinguished port at zero is safe, but every
placement of the smaller original 7 is blocked, then all three links are
active and exactly the pairs using port zero forbid size three.
Each of these pairs has an exterior path of size `2^k - 3`, with `k ≥ 3`.
No exterior path on *any* pair can be shorter by one through five vertices. -/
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
  let M := exteriorForbidden G side b active P
  have exclude (i : Fin 3) (d : ℕ) (hl : 4 ≤ d) (hu : d ≤ 8) : ¬ M i d :=
    fun hm => safe ⟨i,d,.inl ⟨hl,hu⟩,hm⟩
  have no0 : ¬ M 0 3 := fun hm => safe ⟨0,3,.inr ⟨rfl,rfl⟩,hm⟩
  have both (i : Fin 3) : M i 3 ↔ i ≠ 0 := by
    refine ⟨fun h hi => no0 (hi ▸ h),fun hn => ?_⟩
    obtain ⟨j,d,hd,hm⟩ := blocked (-i)
    change (4 ≤ d ∧ d ≤ 7) ∨ (j ≠ -i ∧ d = 3) at hd
    obtain ⟨hj,rfl⟩ := hd.resolve_left (fun h => exclude j d h.1 (by omega) hm)
    have j0 : j ≠ 0 := fun h => no0 (h ▸ hm)
    have eq : j = i :=
      (show ∀ i j : Fin 3, i ≠ 0 → j ≠ 0 → j ≠ -i → j = i by decide) i j hn j0 hj
    exact eq ▸ hm
  have all (j : Fin 3) : active j := by
    have h1 := (both 1).mpr (by decide)
    have h2 := (both 2).mpr (by decide)
    rcases (show j = 0 ∨ j = 1 ∨ j = 2 by omega) with rfl|rfl|rfl
    · exact h1.2.1
    · exact h2.2.1
    · exact h1.1
  refine ⟨all,both,exclude,?_⟩
  intro i hi
  obtain ⟨_,_,_,_,q,hq,hout,hP⟩ := (both i).mpr hi
  obtain ⟨k,hk,he⟩ := powers _ hP
  have hk' : 3 ≤ k := by
    have hne : b (i+1) ≠ b (i+2) :=
      inj.ne ((show ∀ i : Fin 3, i+1 ≠ i+2 by decide) i)
    have hlen : q.length ≠ 0 := fun hn => hne (Walk.eq_of_length_eq_zero hn)
    by_contra hc
    have h2 : k = 2 := by omega
    rw [h2] at he
    omega
  refine ⟨q,k,hq,hout,hk',he ▸ hP,he,?_⟩
  intro j t ht htin
  by_contra hn
  let d := q.length + 3 - t.length
  have hl : 4 ≤ d := by unfold d; omega
  have hu : d ≤ 8 := by unfold d; omega
  have heq : t.length + 1 + d = q.length + 1 + 3 := by unfold d; omega
  exact exclude j d hl hu ⟨all _,all _,by omega,by omega,t,ht,htin,heq.symm ▸ hP⟩


/-- The physical graph B, with the vertex numbering shifted down by one. -/
def exteriorGraphB : SimpleGraph (Fin 8) :=
  SimpleGraph.fromRel fun x y =>
    (x,y) ∈ [(0,3),(0,4),(1,5),(1,6),(2,5),(2,7),(3,4),(3,6),(3,7),(4,5),(6,7)]

private instance : DecidableRel exteriorGraphB.Adj := by
  unfold exteriorGraphB
  infer_instance

private theorem B_witness (i : Fin 3) (d : ℕ) (hd : regionCount 6 0 i d) :
    ∃ (s : List (Fin 8)) (hn : s ≠ []), s.head hn = (i+1).castLE (show 3 ≤ 8 by decide) ∧
      s.getLast hn = (i+2).castLE (show 3 ≤ 8 by decide) ∧ s.length = d ∧
      s.Nodup ∧ s.IsChain exteriorGraphB.Adj := by
  change (4 ≤ d ∧ d ≤ 8) ∨ (i = 0 ∧ d = 3) at hd
  rcases (show i = 0 ∨ i = 1 ∨ i = 2 by omega) with rfl|rfl|rfl
  · have lo : 3 ≤ d := by omega
    have hi : d ≤ 8 := by omega
    interval_cases d
    · exact ⟨[1,5,2], by decide, by decide⟩
    · exact ⟨[1,6,7,2], by decide, by decide⟩
    · exact ⟨[1,6,3,7,2], by decide, by decide⟩
    · exact ⟨[1,5,4,3,7,2], by decide, by decide⟩
    · exact ⟨[1,5,4,0,3,7,2], by decide, by decide⟩
    · exact ⟨[1,5,4,0,3,6,7,2], by decide, by decide⟩
  · have lo : 4 ≤ d := by omega
    have hi : d ≤ 8 := by omega
    interval_cases d
    · exact ⟨[2,5,4,0], by decide, by decide⟩
    · exact ⟨[2,5,4,3,0], by decide, by decide⟩
    · exact ⟨[2,5,1,6,3,0], by decide, by decide⟩
    · exact ⟨[2,5,1,6,3,4,0], by decide, by decide⟩
    · exact ⟨[2,5,1,6,7,3,4,0], by decide, by decide⟩
  · have lo : 4 ≤ d := by omega
    have hi : d ≤ 8 := by omega
    interval_cases d
    · exact ⟨[0,3,6,1], by decide, by decide⟩
    · exact ⟨[0,3,4,5,1], by decide, by decide⟩
    · exact ⟨[0,3,7,2,5,1], by decide, by decide⟩
    · exact ⟨[0,3,6,7,2,5,1], by decide, by decide⟩
    · exact ⟨[0,3,4,5,2,7,6,1], by decide, by decide⟩

/-- Exact simple-path spectrum of the concrete graph B between all
three port pairs. The lower bounds use only nonadjacency and the absence
of a common neighbor on the two pairs using port zero. -/
theorem exterior_B_spectrum (i : Fin 3) (d : ℕ) :
    regionCount 6 0 i d ↔ ∃ t : exteriorGraphB.Walk
      ((i+1).castLE (show 3 ≤ 8 by decide)) ((i+2).castLE (show 3 ≤ 8 by decide)),
        t.IsPath ∧ t.length + 1 = d := by
  constructor
  · intro hd
    obtain ⟨s,hn,hs,he,hl,hnd,hc⟩ := B_witness i d hd
    rw [← hs, ← he]
    refine ⟨.ofSupport s hn hc,?_,?_⟩
    · rwa [Walk.isPath_def, Walk.support_ofSupport]
    · rw [← Walk.length_support, Walk.support_ofSupport, hl]
  · rintro ⟨t,ht,rfl⟩
    have ne : ∀ i : Fin 3, (i+1).castLE (show 3 ≤ 8 by decide) ≠
        (i+2).castLE (show 3 ≤ 8 by decide) := by decide
    have nonadj : ∀ i : Fin 3, ¬ exteriorGraphB.Adj ((i+1).castLE (show 3 ≤ 8 by decide))
        ((i+2).castLE (show 3 ≤ 8 by decide)) := by decide
    have noCommon : ∀ i : Fin 3, i ≠ 0 → ∀ z, exteriorGraphB.Adj
        ((i+1).castLE (show 3 ≤ 8 by decide)) z →
        ¬ exteriorGraphB.Adj z ((i+2).castLE (show 3 ≤ 8 by decide)) := by decide
    have h₀ : t.length ≠ 0 := fun e => ne i (Walk.eq_of_length_eq_zero e)
    have h₁ : t.length ≠ 1 := fun e => nonadj i (Walk.adj_of_length_eq_one e)
    have h₂ : i ≠ 0 → t.length ≠ 2 := by
      intro hi he
      have h := t.adj_getVert_succ (i := 0) (by omega)
      have h' := t.adj_getVert_succ (i := 1) (by omega)
      rw [Walk.getVert_zero] at h
      rw [show 1 + 1 = t.length from he.symm, Walk.getVert_length] at h'
      exact noCommon i hi _ h h'
    have hu := ht.length_lt
    rw [Fintype.card_fin] at hu
    change (4 ≤ t.length + 1 ∧ t.length + 1 ≤ 8) ∨ (i = 0 ∧ t.length + 1 = 3)
    omega

/-- An embedded B with the specified active links in a target-free graph
is safe against the entire exterior at once. Extra edges are allowed. -/
theorem exterior_B_safe (G : SimpleGraph V) (side : V → Bool) (b : Fin 3 → V)
    (active : Fin 3 → Prop) (P : Set ℕ) (site : exteriorGraphB →g G)
    (inj : Function.Injective b) (emb : Function.Injective site)
    (ext : ∀ i, side (b i) = false) (ins : ∀ j, side (site j) = true)
    (link : ∀ i, active i → G.Adj (b i) (site (i.castLE (show 3 ≤ 8 by decide))))
    (free : ∀ (x : V) (c : G.Walk x x), c.IsCycle → c.length ∉ P) :
    ¬ exteriorBlocked (exteriorForbidden G side b active P) 6 0 := by
  intro h
  have ht := close_passage G side b (fun i => site (i.castLE (show 3 ≤ 8 by decide)))
    active P 6 0 ext inj link (by
      intro i _ _ d hd
      obtain ⟨t,ht,rfl⟩ := (exterior_B_spectrum i d).mp hd
      refine ⟨t.map site,?_,?_,by rw [Walk.length_map]⟩
      · rw [Walk.isPath_def, Walk.support_map]
        exact ht.support_nodup.map emb
      · intro x hx
        rw [Walk.support_map,List.mem_map] at hx
        obtain ⟨y,_,rfl⟩ := hx
        exact ins y) h
  obtain ⟨x,c,hc,hp,_⟩ := ht
  exact free x c hc hp

end Erdos64
