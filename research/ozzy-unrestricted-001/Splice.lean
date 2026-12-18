import OrdinaryEG.Ear

/-! Two paths of arbitrary lengths. Positions of shared vertices may differ
and the paths may meet in different orders. -/
namespace OzzySplice
open SimpleGraph

variable {V : Type*} {G : SimpleGraph V} {x y t : V} {p : G.Walk x y} {q : G.Walk x t}

/-- The sum of the two positive distances to a shared vertex. The far
endpoint is allowed. -/
def Hit (p : G.Walk x y) (q : G.Walk x t) (d : ℕ) : Prop :=
  ∃ i j : ℕ, 0 < i ∧ i ≤ p.length ∧ 0 < j ∧ j ≤ q.length ∧
    p.getVert i = q.getVert j ∧ i+j = d

/-- Empty open rectangle between the common origin and an observed hit.
Only the two chosen segments are constrained. Overlaps elsewhere are allowed. -/
theorem box (hp : p.IsPath) (hq : q.IsPath) {i j : ℕ}
    (li : i ≤ p.length) (lj : j ≤ q.length)
    (e : p.getVert i = q.getVert j) (size : 3 ≤ i+j)
    (clear : ∀ a b, 0 < a → a < i → 0 < b → b < j → p.getVert a ≠ q.getVert b) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = i+j := by
  classical
  let z := p.getVert i
  have zp : z ∈ p.support := Walk.mem_support_iff_exists_getVert.mpr ⟨i,rfl,li⟩
  have zq : z ∈ q.support := Walk.mem_support_iff_exists_getVert.mpr ⟨j,e.symm,lj⟩
  have lp : (p.takeUntil z zp).length = i :=
    hp.getVert_injOn (p.length_takeUntil_le_length zp) li (Walk.getVert_length_takeUntil zp)
  have lq : (q.takeUntil z zq).length = j :=
    hq.getVert_injOn (q.length_takeUntil_le_length zq) lj
      ((Walk.getVert_length_takeUntil zq).trans e)
  have bound : 3 ≤ (p.takeUntil z zp).length + (q.takeUntil z zq).length := by
    omega
  have meet : ∀ w ∈ (p.takeUntil z zp).support,
      w ∈ (q.takeUntil z zq).support → w = x ∨ w = z := by
    intro w wp wq
    obtain ⟨a,ea,la⟩ := Walk.mem_support_iff_exists_getVert.mp wp
    obtain ⟨b,eb,lb⟩ := Walk.mem_support_iff_exists_getVert.mp wq
    rw [Walk.getVert_takeUntil zp la] at ea
    rw [Walk.getVert_takeUntil zq lb] at eb
    by_cases ha : a = 0
    · exact .inl (by subst a; simpa using ea.symm)
    by_cases hb : b = 0
    · exact .inl (by subst b; simpa using eb.symm)
    by_cases h : a = i
    · exact .inr (by subst a; exact ea.symm)
    by_cases h' : b = j
    · exact .inr (by subst b; exact eb.symm.trans e.symm)
    exact (clear a b (by omega) (by omega) (by omega) (by omega) (ea.trans eb.symm)).elim
  refine ⟨_,OrdinaryEG.isCycle_append_reverse (hp.takeUntil zp) (hq.takeUntil zq)
    meet bound,?_⟩
  rw [Walk.length_append,Walk.length_reverse,lp,lq]

/-- The first collision measured by *sum* of positions gives a simple
cycle through the prescribed endpoint. -/
theorem least_hit (hp : p.IsPath) (hq : q.IsPath)
    (first : p.getVert 1 ≠ q.getVert 1) {d : ℕ}
    (hit : Hit p q d) (least : ∀ r, Hit p q r → d ≤ r) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = d := by
  classical
  obtain ⟨i,j,hi,li,hj,lj,e,ij⟩ := hit
  subst d
  have size : 3 ≤ i+j := by
    by_contra h
    have a : i = 1 := by omega
    have b : j = 1 := by omega
    exact first (by rwa [a,b] at e)
  refine box hp hq li lj e size ?_
  intro a b pa sa pb sb eq
  have h := least (a+b) ⟨a,b,pa,by omega,pb,by omega,eq,rfl⟩
  omega

/-- A power among these least sums suffices, even when p and q are
unequal and neither path has power length. -/
theorem dyadic_hit (hp : p.IsPath) (hq : q.IsPath)
    (first : p.getVert 1 ≠ q.getVert 1) {k : ℕ}
    (hit : Hit p q (2^k)) (least : ∀ r, Hit p q r → 2^k ≤ r) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = 2^k :=
  least_hit hp hq first hit least

variable {q : G.Walk x y}

/-- Two different end choices give terminal cycles with a saving equal
to at least the spread of any two specified internal position sums. -/
theorem two_ends (hp : p.IsPath) (hq : q.IsPath)
    (first : p.getVert 1 ≠ q.getVert 1)
    (last : p.reverse.getVert 1 ≠ q.reverse.getVert 1)
    {r i j : ℕ} (early : Hit p q r)
    (ordered : r ≤ i+j) (li : i < p.length) (lj : j < q.length) (late : p.getVert i = q.getVert j) :
    ∃ a : G.Walk x x, ∃ b : G.Walk y y,
      a.IsCycle ∧ b.IsCycle ∧ a.length ≤ r ∧ b.length + i + j ≤ p.length + q.length ∧
      a.length + b.length + (i+j-r) ≤ p.length + q.length := by
  classical
  have h : ∃ d, Hit p q d := ⟨r,early⟩
  have back : Hit p.reverse q.reverse (p.length-i+(q.length-j)) := by
    refine ⟨p.length-i,q.length-j,by omega,by simp,by omega,by simp,?_,rfl⟩
    rw [Walk.getVert_reverse,Walk.getVert_reverse,Nat.sub_sub_self li.le,
      Nat.sub_sub_self lj.le,late]
  have h' : ∃ d, Hit p.reverse q.reverse d := ⟨_,back⟩
  obtain ⟨a,ha,da⟩ := least_hit hp hq first (Nat.find_spec h) (fun _ => Nat.find_min' h)
  obtain ⟨b,hb,db⟩ := least_hit hp.reverse hq.reverse last (Nat.find_spec h')
    (fun _ => Nat.find_min' h')
  have A := Nat.find_min' h early
  have B := Nat.find_min' h' back
  exact ⟨a,b,ha,hb,by omega,by omega,by omega⟩

/-- Numerical consequence of the independent choices within each block.
With maximum power eight only two blocks of shortest length two survive. -/
theorem short_chain {blocks base top : ℕ} (many : 2 ≤ blocks)
    (small : 2*blocks ≤ base) (long_choice : base + 4 ≤ top) (cap : top ≤ 8) :
    blocks = 2 ∧ base = 4 ∧ top = 8 := by
  omega

/-- All possible lengths in the chain lie in a factor-three window.
In particular two different powers from that window are consecutive. -/
theorem consecutive {blocks base r s : ℕ} (small : 2*blocks ≤ base)
    (lo : base ≤ 2^r) (hi : 2^s ≤ base + 4*blocks) (lt : r < s) :
    s = r+1 := by
  by_contra h
  have b : (2 : ℕ)^(r+2) ≤ 2^s := Nat.pow_le_pow_right (by decide) (by omega)
  rw [pow_add] at b
  have pos : 0 < (2 : ℕ)^r := Nat.pow_pos (by decide)
  omega

/-- Record an ordered list of selected path segments by counting each
join at the end of the previous segment. Every new list of arrivals
must avoid all previously counted vertices. -/
inductive Segments (G : SimpleGraph V) (start : V) : V → List V → ℕ → Prop
  | empty : Segments G start start [] 0
  | more {u v : V} {L : List V} {n : ℕ} (old : Segments G start u L n)
      (p : G.Walk u v) (simple : p.IsPath) (fresh : L.Disjoint p.support.tail) :
      Segments G start v (L ++ p.support.tail) (n + p.length)

private lemma stitch {L : List V} {n : ℕ} (h : Segments G x y L n) :
    ∃ c : G.Walk x y, c.length = n ∧ c.support.tail = L ∧ L.Nodup := by
  induction h with
  | empty => exact ⟨.nil,rfl,rfl,by simp⟩
  | more old p simple fresh ih =>
    obtain ⟨c,hc,supp,nd⟩ := ih
    refine ⟨c.append p,by rw [Walk.length_append,hc],
      by rw [Walk.tail_support_append,supp], ?_⟩
    exact List.nodup_append'.mpr ⟨nd,simple.support_nodup.tail,fresh⟩

/-- Any number of switches between source paths is allowed. -/
theorem switch_cycle {L : List V} {n k : ℕ} (h : Segments G x x L n)
    (hk : 2 ≤ k) (len : n = 2^k) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = 2^k := by
  obtain ⟨c,hc,supp,nd⟩ := stitch h
  have pow := Nat.pow_le_pow_right (by decide : 0 < 2) hk
  have bound : 3 ≤ c.length := by omega
  have nonempty : ¬ c.Nil := by
    intro hnil
    have := Walk.length_eq_zero_iff.mpr hnil
    omega
  refine ⟨c,Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_,bound⟩,hc.trans len⟩
  rw [Walk.isPath_def,Walk.support_tail_of_not_nil c nonempty,supp]
  exact nd

end OzzySplice
