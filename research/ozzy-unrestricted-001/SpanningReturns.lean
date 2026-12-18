import DevineReturn

/-! A spanning sequence of dyadic ears in the deficit-two minimum.
The forbidden edge can depend on the set already reached. -/

namespace OzzyReturn
open OrdinaryEG SimpleGraph Finset
variable {V : Type*} [DecidableEq V] {G : SimpleGraph V}
  {A K S : Finset V}

private def charge (T : Finset V) (u v x : V) : ℕ :=
  (if x = u then if v ∈ T then 1 else 0 else 0) +
  (if x = v then if u ∈ T then 1 else 0 else 0)

private lemma drop_degree [DecidableRel G.Adj] (u v x : V) (T : Finset V)
    [DecidableRel (G.deleteEdges {s(u,v)}).Adj] :
    degOn G T x ≤ degOn (G.deleteEdges {s(u,v)}) T x + charge T u v x := by
  let F := G.deleteEdges {s(u,v)}
  let B := T.filter (F.Adj x)
  by_cases hit : (x = u ∧ v ∈ T) ∨ (x = v ∧ u ∈ T)
  · have cover : T.filter (G.Adj x) ⊆ insert (if x = u then v else u) B := by
      intro y hy
      obtain ⟨yt,adj⟩ := mem_filter.mp hy
      by_cases eq : s(x,y) = s(u,v)
      · apply mem_insert.mpr
        left
        rcases Sym2.eq_iff.mp eq with ⟨a,b⟩ | ⟨a,b⟩ <;> split <;> grind
      apply mem_insert_of_mem
      exact mem_filter.mpr ⟨yt,deleteEdges_adj.mpr ⟨adj,fun e => eq (Set.mem_singleton_iff.mp e)⟩⟩
    have paid : 1 ≤ charge T u v x := by unfold charge; split_ifs <;> grind
    exact (card_le_card cover).trans ((card_insert_le _ _).trans (Nat.add_le_add_left paid _))
  · refine le_trans (card_le_card ?_) (Nat.le_add_right B.card (charge T u v x))
    intro y hy
    obtain ⟨yt,adj⟩ := mem_filter.mp hy
    refine mem_filter.mpr ⟨yt,deleteEdges_adj.mpr ⟨adj,fun e => hit ?_⟩⟩
    rcases Sym2.eq_iff.mp (Set.mem_singleton_iff.mp e) with ⟨a,b⟩ | ⟨a,b⟩
    · exact Or.inl ⟨a,b ▸ yt⟩
    · exact Or.inr ⟨a,b ▸ yt⟩

private lemma total_charge (u v : V) (dis : Disjoint K A) :
    (∑ x ∈ K, charge (K ∪ A) u v x) + (∑ x ∈ K, charge A u v x) ≤ 2 := by
  have hu := fun (h : u ∈ K) => disjoint_left.mp dis h
  have hv := fun (h : v ∈ K) => disjoint_left.mp dis h
  simp only [charge, sum_add_distrib, sum_ite_eq', mem_union]
  split_ifs <;> grind

/-- A return remains even after an arbitrary single edge is erased,
including an edge entirely inside K. -/
theorem avoid_one [DecidableRel G.Adj] {N : ℕ}
    (small : ∀ (F : SimpleGraph V) [DecidableRel F.Adj], DefectBound F N)
    (size : K.card + 1 ≤ N) (dis : Disjoint K A) (old : A.Nonempty)
    (ne : K.Nonempty) (avoid : ¬ DyadicOn G (K ∪ A))
    (full : ∀ x ∈ K, 3 ≤ degOn G (K ∪ A) x) (u v : V) :
    DyadicReturn (G.deleteEdges {s(u,v)}) A K := by
  classical
  let F := G.deleteEdges {s(u,v)}
  have cut : 3 ≤ ∑ x ∈ K, degOn G A x := by
    have cost : 3 ≤ deficit G K := by
      by_contra! h
      exact avoid ((small G K ne (by omega) (by omega)).mono subset_union_left)
    refine cost.trans (sum_le_sum ?_)
    intro x hx
    have d := full x hx
    unfold degOn at *
    rw [filter_union] at d
    have := d.trans (card_union_le _ _)
    omega
  apply robust_return small size dis old
  · intro z hz h
    apply avoid
    exact (h.mapLe (deleteEdges_le _)).mono
      (insert_subset (mem_union_right _ hz) subset_union_left)
  have lost : (∑ x ∈ K, (3 - degOn F (K ∪ A) x)) ≤ ∑ x ∈ K, charge (K ∪ A) u v x := by
    refine sum_le_sum fun x hx => Nat.sub_le_iff_le_add.mpr ?_
    rw [add_comm]
    exact (full x hx).trans (drop_degree (G := G) u v x _)
  have kept : 3 ≤ (∑ x ∈ K, degOn F A x) + ∑ x ∈ K, charge A u v x := by
    rw [← sum_add_distrib]
    exact cut.trans (sum_le_sum fun x _ => drop_degree u v x A)
  rw [add_comm] at kept
  exact (Nat.add_le_add lost (Nat.sub_le_iff_le_add.mpr kept)).trans (total_charge u v dis)

/-- Only the newly exposed vertices form the interior of each ear.
The sequence terminates exactly when the prescribed set has been covered. -/
inductive Growth (S : Finset V) (F : Finset V → SimpleGraph V) : Finset V → Prop
  | done : Growth S F S
  | ear {A : Finset V} {a b : V} (p : (F A).Walk a b) (k : ℕ)
    (ha : a ∈ A) (hb : b ∈ A) (ne : a ≠ b) (hp : p.IsPath)
    (pos : 1 ≤ k) (len : p.length = 2 ^ k)
    (inside : ∀ z ∈ p.support, z ≠ a → z ≠ b → z ∈ S \ A)
    (larger : A ⊂ A ∪ p.support.toFinset)
    (next : Growth S F (A ∪ p.support.toFinset)) : Growth S F A

/-- Start with any set containing the deficient vertices. At each
stage the rule specifies a forbidden edge, even if it is internal. -/
theorem spanning [DecidableRel G.Adj] {N : ℕ} {A : Finset V}
    (small : ∀ (F : SimpleGraph V) [DecidableRel F.Adj], DefectBound F N)
    (avoid : ¬ DyadicOn G S) (sub : A ⊆ S) (old : A.Nonempty)
    (size : (S \ A).card + 1 ≤ N) (full : ∀ x ∈ S \ A, 3 ≤ degOn G S x)
    (u v : Finset V → V) :
    Growth S (fun T => G.deleteEdges {s(u T,v T)}) A := by
  classical
  by_cases eq : A = S
  · subst A
    exact .done
  have ne : (S \ A).Nonempty := by
    obtain ⟨x,hx,na⟩ := (ssubset_iff_of_subset sub).mp (Finset.ssubset_iff_subset_ne.mpr ⟨sub,eq⟩)
    exact ⟨x,mem_sdiff.mpr ⟨hx,na⟩⟩
  have dis : Disjoint (S \ A) A := disjoint_left.mpr fun _ h => (mem_sdiff.mp h).2
  obtain ⟨a,b,p,k,ha,hb,ab,hp,hk,hl,hi⟩ :=
    avoid_one (G := G) small size dis old ne (by rwa [sdiff_union_of_subset sub])
      (by rwa [sdiff_union_of_subset sub]) (u A) (v A)
  have larger : A ⊂ A ∪ p.support.toFinset := by
    apply (ssubset_iff_of_subset subset_union_left).mpr
    by_contra! bad
    have short : p.support.toFinset ⊆ {a,b} := by
      intro z hz
      by_contra h
      simp only [mem_insert,mem_singleton,not_or] at h
      exact (mem_sdiff.mp (hi z (List.mem_toFinset.mp hz) h.1 h.2)).2
        (bad z (mem_union_right _ hz))
    have bound := card_le_card short
    rw [List.toFinset_card_of_nodup hp.support_nodup, Walk.length_support, card_pair ab, hl] at bound
    have := Nat.pow_le_pow_right (by decide : 0 < 2) hk
    omega
  have inS : A ∪ p.support.toFinset ⊆ S := by
    intro z hz
    rcases mem_union.mp hz with h | h
    · exact sub h
    by_cases ha' : z = a
    · exact ha'.symm ▸ sub ha
    by_cases hb' : z = b
    · exact hb'.symm ▸ sub hb
    exact (mem_sdiff.mp (hi z (List.mem_toFinset.mp h) ha' hb')).1
  have rem : S \ (A ∪ p.support.toFinset) ⊆ S \ A := by
    intro z hz
    obtain ⟨h,n⟩ := mem_sdiff.mp hz
    exact mem_sdiff.mpr ⟨h,fun hz => n (mem_union_left _ hz)⟩
  refine .ear p k ha hb ab hp hk hl hi larger ?_
  exact spanning small avoid inS (old.mono subset_union_left)
    ((Nat.add_le_add_right (card_le_card rem) 1).trans size) (fun x h => full x (rem h)) u v
termination_by S.card - A.card
decreasing_by
  have := card_lt_card larger
  have := card_le_card inS
  omega

end OzzyReturn
