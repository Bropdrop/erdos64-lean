import Splice
import Mathlib.Data.List.Perm.Subperm

/-! Independent replacements with unequal lengths, in any order.
An option on a cycle of length 2h+1 can have cost difference one. -/
namespace OzzyClose
open SimpleGraph OzzySplice List
variable {V : Type*} {G : SimpleGraph V} {x y : V} {L : List V}
  {base : ℕ} {D : List ℕ}

/-- L reserves all arrivals of all alternatives. Every step has a shorter
and a longer version. A fixed step uses the same path twice, at cost zero. -/
inductive Route (G : SimpleGraph V) (x : V) : V → List V → ℕ → List ℕ → Prop
  | start : Route G x x [] 0 []
  | add {u v : V} {A : List V} {n d : ℕ} {ds : List ℕ}
      (old : Route G x u A n ds)
      (p q : G.Walk u v) (hp : p.IsPath) (hq : q.IsPath)
      (fp : A.Disjoint p.support.tail) (fq : A.Disjoint q.support.tail)
      (gap : q.length = p.length + d) :
      Route G x v (A ++ p.support.tail ++ q.support.tail) (n+p.length) (d::ds)

/-- Every selection specifies actual simple segments with the exact length. -/
theorem realize (h : Route G x y L base D) {choices : List ℕ} (sub : choices <+ D) :
    ∃ A : List V, A ⊆ L ∧ Segments G x y A (base+choices.sum) := by
  induction h generalizing choices with
  | start =>
    cases sub
    exact ⟨[],by simp,by simpa using (Segments.empty (G := G) (start := x))⟩
  | @add u v A n d ds old p q hp hq fp fq gap ih =>
    cases sub with
    | cons _ s =>
      obtain ⟨B,inc,seg⟩ := ih s
      have fresh : B.Disjoint p.support.tail :=
        List.disjoint_left.mpr fun _ b => List.disjoint_left.mp fp (inc b)
      refine ⟨B ++ p.support.tail,?_,?_⟩
      · exact (show B ++ p.support.tail ⊆ A ++ p.support.tail ++ q.support.tail from by
          intro z hz
          simp only [mem_append] at *
          exact .inl (hz.imp_left (fun h => inc h)))
      · rw [Nat.add_right_comm]
        exact seg.more p hp fresh
    | cons_cons _ s =>
      obtain ⟨B,inc,seg⟩ := ih s
      have fresh : B.Disjoint q.support.tail :=
        List.disjoint_left.mpr fun _ b => List.disjoint_left.mp fq (inc b)
      refine ⟨B ++ q.support.tail,?_,?_⟩
      · intro z hz
        simp only [mem_append] at *
        exact hz.imp_left (fun h => Or.inl (inc h))
      · rw [List.sum_cons]
        convert seg.more q hq fresh using 1
        omega

/-- No gaps in the subset sums. A new increment may be at most one
larger than the sum of the increments already available. -/
inductive Dense : List ℕ → Prop
  | nil : Dense []
  | step {d : ℕ} {ds : List ℕ} (tail : Dense ds) (small : d ≤ ds.sum+1) :
      Dense (d::ds)

theorem cover (dense : Dense D) (m : ℕ) (bound : m ≤ D.sum) :
    ∃ C : List ℕ, C <+ D ∧ C.sum = m := by
  induction dense generalizing m with
  | nil =>
    simp only [List.sum_nil] at bound
    exact ⟨[],.slnil,by simp; omega⟩
  | @step d ds tail small ih =>
    rw [List.sum_cons] at bound
    by_cases h : m ≤ ds.sum
    · obtain ⟨C,sub,len⟩ := ih m h
      exact ⟨C,.cons d sub,len⟩
    obtain ⟨C,sub,len⟩ := ih (m-d) (by omega)
    exact ⟨d::C,.cons_cons d sub,by rw [List.sum_cons,len]; omega⟩

/-- An interval of exact cycle lengths, without a constraint on the
geometric order of the increments. -/
theorem close (route : Route G x x L base D) {E : List ℕ} (perm : E.Perm D)
    (dense : Dense E) {k : ℕ} (hk : 2 ≤ k)
    (lo : base ≤ 2^k) (hi : 2^k ≤ base+D.sum) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = 2^k := by
  have eq := perm.sum_eq
  obtain ⟨C,sub,len⟩ := cover dense (2^k-base) (by omega)
  obtain ⟨B,p,s⟩ := sub.subperm.trans perm.subperm
  obtain ⟨_,_,h⟩ := realize route s
  have := p.sum_eq
  exact switch_cycle h hk (by omega)

/-- The long choice uses the shifted path and its return. Enough
independent shortening closes the exact power. -/
theorem close_shift (route : Route G x x L base D) {E : List ℕ} (perm : E.Perm D)
    (dense : Dense E) {k d : ℕ} (hk : 4 ≤ k) (pos : 1 ≤ d)
    (original : base+D.sum+1 = 2^k+d) (enough : d ≤ D.sum+1) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = 2^k :=
  close route perm dense (by omega) (by omega) (by omega)

/-- Two independent unit extensions can join two (P−1) paths to 2P. -/
theorem close_pair (route : Route G x x L base D) {E : List ℕ} (perm : E.Perm D)
    (dense : Dense E) {k : ℕ} (hk : 2 ≤ k)
    (original : base+2 = 2^k + 2^k) (enough : 2 ≤ D.sum) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = 2^(k+1) := by
  apply close route perm dense (by omega)
  · rw [pow_succ]; omega
  · rw [pow_succ]; omega

/-- Two increments of one and two increments of two suffice for
every return of length one through seven. Order on the route is free. -/
theorem seven (route : Route G x x L base D) (costs : [2,2,1,1].Perm D)
    {k d : ℕ} (hk : 4 ≤ k) (pos : 1 ≤ d) (small : d ≤ 7)
    (original : base+D.sum+1 = 2^k+d) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = 2^k := by
  have dense : Dense [2,2,1,1] :=
    .step (.step (.step (.step .nil (by decide)) (by decide)) (by decide)) (by decide)
  apply close_shift route costs dense hk pos original
  have sum : D.sum = 6 := costs.sum_eq.symm.trans (by decide)
  omega

/-- Two odd cycles supplying two unit increases for distinct equal
shifted paths. No other length choices are needed. -/
theorem odd_pair (route : Route G x x L base [1,1]) {k : ℕ} (hk : 4 ≤ k)
    (original : base+2 = 2^k + 2^k) :
    ∃ c : G.Walk x x, c.IsCycle ∧ c.length = 2^(k+1) :=
  close_pair route (List.Perm.refl _) (.step (.step .nil (by decide)) (by decide))
    (by omega : 2 ≤ k) original (by decide)

end OzzyClose
