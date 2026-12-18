import OrdinaryEG.Lift

/-! A three-spoke comparison. Any two deficient vertices with no
(power - 2) link jointly reach every third vertex by such links. -/
namespace OzzySpokes
open OrdinaryEG SimpleGraph Finset
variable {V : Type*} {G : SimpleGraph V} {K : Finset V} {h a b z : V}

def Link (G : SimpleGraph V) (K : Finset V) (a b : V) : Prop :=
  ∃ (p : G.Walk a b) (k : ℕ), p.IsPath ∧ (∀ v ∈ p.support, v ∈ K) ∧
    2 ≤ k ∧ p.length + 2 = 2 ^ k

theorem Link.symm (l : Link G K a b) : Link G K b a := by
  obtain ⟨p,k,hp,hi,hk,hl⟩ := l
  exact ⟨p.reverse,k,hp.reverse,by simpa using hi,hk,by simpa using hl⟩

private def star (G : SimpleGraph V) (h : V) (T : Finset V) : SimpleGraph V where
  Adj u v := (u ≠ h ∧ v ≠ h ∧ G.Adj u v) ∨
    (u = h ∧ v ≠ h ∧ v ∈ T) ∨ (v = h ∧ u ≠ h ∧ u ∈ T)
  symm := by
    constructor
    rintro u v (⟨i,j,e⟩|e|e)
    · exact .inl ⟨j,i,e.symm⟩
    · exact .inr (.inr e)
    · exact .inr (.inl e)
  loopless := by
    constructor
    rintro u (⟨_,_,e⟩|⟨i,j,_⟩|⟨i,j,_⟩)
    · exact G.irrefl e
    · exact j i
    · exact j i

private lemma keep {T : Finset V} (out : h ∉ K) {u v : V}
    (p : (star G h T).Walk u v) (hi : ∀ x ∈ p.support, x ∈ K) :
    ∀ e ∈ p.edges, e ∈ G.edgeSet := by
  intro e
  refine Sym2.inductionOn e ?_
  intro x y he
  have hx := hi x (Walk.mem_support_of_mem_edges he (Sym2.mem_mk_left x y))
  have hy := hi y (Walk.mem_support_of_mem_edges he (Sym2.mem_mk_right x y))
  rcases p.adj_of_mem_edges he with ⟨_,_,e⟩ | ⟨eq,_⟩ | ⟨eq,_⟩
  · exact G.mem_edgeSet.mpr e
  · exact (out (eq ▸ hx)).elim
  · exact (out (eq ▸ hy)).elim

theorem three_spokes [DecidableEq V] [DecidableRel G.Adj] {N : ℕ}
    (small : ∀ (F : SimpleGraph V) [DecidableRel F.Adj], DefectBound F N)
    (size : K.card + 1 ≤ N) (out : h ∉ K) (avoid : ¬ DyadicOn G K)
    (cost : deficit G K ≤ 4) (ha : a ∈ K) (hb : b ∈ K) (hz : z ∈ K)
    (ab : a ≠ b) (az : a ≠ z) (bz : b ≠ z)
    (da : degOn G K a ≤ 2) (db : degOn G K b ≤ 2) :
    Link G K a b ∨ Link G K a z ∨ Link G K b z := by
  classical
  let T : Finset V := {a,b,z}
  let F := star G h T
  have sub : T ⊆ K := insert_subset ha (insert_subset hb (singleton_subset_iff.mpr hz))
  have ct : T.card = 3 := by simp [T,ab,az,bz]
  have deg : 3 ≤ degOn F (insert h K) h := by
    rw [← ct]
    apply card_le_card
    intro v hv
    exact mem_filter.mpr ⟨mem_insert_of_mem (sub hv),.inr (.inl
      ⟨rfl,fun e => out (e ▸ sub hv),hv⟩)⟩
  have pay : deficit F (insert h K) ≤ 2 := by
    have step (v : V) (hv : v ∈ K) :
        (3-degOn F (insert h K) v) + (if a = v then 1 else 0) +
          (if b = v then 1 else 0) ≤ 3-degOn G K v := by
      have vh : v ≠ h := fun eq => out (eq ▸ hv)
      have old : K.filter (G.Adj v) ⊆ (insert h K).filter (F.Adj v) := by
        intro w hw
        obtain ⟨wk,e⟩ := mem_filter.mp hw
        exact mem_filter.mpr ⟨mem_insert_of_mem wk,.inl ⟨vh,fun eq => out (eq ▸ wk),e⟩⟩
      have plus (t : v ∈ T) : degOn G K v + 1 ≤ degOn F (insert h K) v := by
        have gone : h ∉ K.filter (G.Adj v) := fun h => out (mem_filter.mp h).1
        unfold degOn
        rw [← card_insert_of_notMem gone]
        exact card_le_card (insert_subset (mem_filter.mpr
          ⟨mem_insert_self _ _,.inr (.inr ⟨rfl,vh,t⟩)⟩) old)
      have le : degOn G K v ≤ degOn F (insert h K) v := card_le_card old
      by_cases eq : a = v
      · subst v
        have := plus (by simp [T])
        simp [Ne.symm ab]
        omega
      by_cases e : b = v
      · subst v
        have := plus (by simp [T])
        simp [ab]
        omega
      simp [eq,e]
      omega
    have total := sum_le_sum step
    rw [sum_add_distrib,sum_add_distrib,sum_ite_eq,sum_ite_eq] at total
    simp only [ha,hb,ite_true] at total
    unfold deficit at *
    rw [sum_insert out]
    omega
  have cyc := small F (insert h K) (insert_nonempty _ _) ((card_insert_le _ _).trans size) pay
  rcases cyc.openHub out with ⟨u,p,k,hp,hk,hl,hi⟩ |
      ⟨u,v,p,k,ne,hu,hv,hp,hi,hk,hl⟩
  · have ed := keep out p hi
    exact (avoid ⟨u,p.transfer G ed,k,hp.transfer ed,hk,by rwa [Walk.length_transfer],
      by rwa [Walk.support_transfer]⟩).elim
  have ed := keep out p hi
  have L : Link G K u v := ⟨p.transfer G ed,k,hp.transfer ed,by rwa [Walk.support_transfer],
    hk,by rwa [Walk.length_transfer]⟩
  have R := L.symm
  change (star G h T).Adj h u at hu
  change (star G h T).Adj v h at hv
  simp [star,T] at hu hv
  grind

theorem matching {c d : V} (R : V → Prop)
    (ac : R a ∨ R c) (ad : R a ∨ R d) (bc : R b ∨ R c) (bd : R b ∨ R d) :
    (R a ∧ R b) ∨ (R c ∧ R d) := by
  grind

/-- If neither spoke can be short and the two deficient vertices
have no link to each other, the new spoke has at least 14 edges. -/
theorem long_spoke [DecidableEq V] [DecidableRel G.Adj] {N : ℕ}
    (small : ∀ (F : SimpleGraph V) [DecidableRel F.Adj], DefectBound F N)
    (size : K.card + 1 ≤ N) (out : h ∉ K) (avoid : ¬ DyadicOn G K)
    (cost : deficit G K ≤ 4) (ha : a ∈ K) (hb : b ∈ K) (hz : z ∈ K)
    (ab : a ≠ b) (az : a ≠ z) (bz : b ≠ z)
    (da : degOn G K a ≤ 2) (db : degOn G K b ≤ 2)
    (none : ¬ Link G K a b)
    (far : ∀ u, u = a ∨ u = b → ∀ p : G.Walk u z, p.IsPath →
      (∀ v ∈ p.support, v ∈ K) → p.length ≠ 2 ∧ p.length ≠ 6) :
    ∃ (u : V) (p : G.Walk u z) (k : ℕ), (u = a ∨ u = b) ∧ p.IsPath ∧
      (∀ v ∈ p.support, v ∈ K) ∧ p.length + 2 = 2^k ∧ 14 ≤ p.length := by
  have step (u : V) (e : u = a ∨ u = b) (L : Link G K u z) :
      ∃ (p : G.Walk u z) (k : ℕ), (u = a ∨ u = b) ∧ p.IsPath ∧
        (∀ v ∈ p.support, v ∈ K) ∧ p.length + 2 = 2^k ∧ 14 ≤ p.length := by
    obtain ⟨p,k,hp,hi,hk,hl⟩ := L
    obtain ⟨n2,n6⟩ := far u e p hp hi
    refine ⟨p,k,e,hp,hi,hl,?_⟩
    have high : 4 ≤ k := by
      by_contra lt
      have : k = 2 ∨ k = 3 := by omega
      rcases this with rfl|rfl <;> omega
    have := Nat.pow_le_pow_right (by decide : 0 < 2) high
    omega
  rcases three_spokes small size out avoid cost ha hb hz ab az bz da db with l|l|l
  · exact (none l).elim
  · exact ⟨a,step a (.inl rfl) l⟩
  · exact ⟨b,step b (.inr rfl) l⟩

end OzzySpokes
