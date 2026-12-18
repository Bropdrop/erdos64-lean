import OrdinaryEG.Lift

/-! A return with missing boundary edges. Compile separately with the
OrdinaryEG supplement of M. Devine, doi:10.5281/zenodo.25368473.
The defect bound remains a hypothesis. -/

namespace OzzyReturn
open OrdinaryEG SimpleGraph Finset

variable {V : Type*} [DecidableEq V] {G : SimpleGraph V} {A K : Finset V}

/-- Convert a path inside K between two boundary incidences into
a return. Coincident outside endpoints would instead close a cycle. -/
private theorem from_inside {a b x y : V} (dis : Disjoint K A)
    (avoid : ∀ z ∈ A, ¬ DyadicOn G (insert z K))
    (ha : a ∈ A) (hb : b ∈ A) (xa : G.Adj x a) (yb : G.Adj y b)
    (p : G.Walk x y) (hp : p.IsPath) (pin : ∀ v ∈ p.support, v ∈ K)
    (diff : x = y → a ≠ b) {k : ℕ} (hk : 1 ≤ k) (len : p.length + 2 = 2^k) :
    DyadicReturn G A K := by
  have fresh (v) (h : v ∈ A) : v ∉ p.support :=
    fun h' => disjoint_left.mp dis (pin v h') h
  have qpath : (p.concat yb).IsPath :=
    (Walk.isPath_concat yb).mpr ⟨hp,fresh b hb⟩
  have ne : a ≠ b := by
    rintro rfl
    have k2 : 2 ≤ k := by
      by_contra! lt
      obtain rfl : k = 1 := by omega
      have zero : p.length = 0 := by omega
      have he : x = y := by cases p <;> simp_all
      exact diff he rfl
    apply avoid a ha
    have direct : (Walk.cons xa .nil).IsPath := by simp [Walk.cons_isPath_iff, xa.ne]
    apply dyadicOn_of_ear qpath direct _ _ _ k2
    · simpa [Walk.length_concat] using len
    · intro z _ hz
      simpa using hz
    · intro z hz
      simp only [Walk.support_concat, List.mem_append, List.mem_singleton] at hz
      exact hz.elim (fun h => mem_insert_of_mem (pin z h))
        (fun h => mem_insert.mpr (Or.inl h))
    · intro z hz
      simp at hz
      rcases hz with rfl | rfl
      · exact mem_insert_of_mem (pin _ p.start_mem_support)
      · exact mem_insert_self _ _
  refine ⟨a,b,Walk.cons xa.symm (p.concat yb),k,ha,hb,ne,?_,hk,?_,?_⟩
  · apply (Walk.cons_isPath_iff _ _).mpr
    exact ⟨qpath, by simp [Walk.support_concat, fresh a ha, ne]⟩
  · rw [Walk.length_cons, Walk.length_concat]
    omega
  · intro z hz na nb
    simp [Walk.support_concat,na,nb] at hz
    exact pin _ hz

/-- Work in the graph AFTER deleting the unwanted cut edges. The
boundary term counts all remaining cut edges. If an inside site has
two remaining neighbours in A there is an immediate length-two path. -/
theorem robust_return [DecidableRel G.Adj] {N : ℕ}
    (small : ∀ (F : SimpleGraph V) [DecidableRel F.Adj], DefectBound F N)
    (size : K.card + 1 ≤ N) (dis : Disjoint K A) (old : A.Nonempty)
    (avoid : ∀ z ∈ A, ¬ DyadicOn G (insert z K))
    (budget : (∑ x ∈ K, (3 - degOn G (K ∪ A) x)) +
      (3 - ∑ x ∈ K, degOn G A x) ≤ 2) :
    DyadicReturn G A K := by
  classical
  by_cases unique : ∀ v ∈ K, ∀ a ∈ A, ∀ b ∈ A, G.Adj v a → G.Adj v b → a = b
  · obtain ⟨z,hz⟩ := old
    have out : z ∉ K := fun h => disjoint_left.mp dis h hz
    let F := contract G A K z
    have outside : K ⊆ (K ∪ A) \ A :=
      fun x h => mem_sdiff.mpr ⟨mem_union_left _ h,disjoint_left.mp dis h⟩
    have closed : ∀ x ∈ K, ∀ y ∈ (K ∪ A) \ A, G.Adj x y → y ∈ K := by
      intro x _ y hy _
      exact (mem_union.mp (mem_sdiff.mp hy).1).resolve_right (mem_sdiff.mp hy).2
    have sites : (∑ x ∈ K, degOn G A x) ≤ (K.filter fun x => 0 < degOn G A x).card := by
      rw [card_eq_sum_ones, sum_filter]
      refine sum_le_sum fun x hx => ?_
      split
      · apply card_le_one.mpr
        intro a ha b hb
        obtain ⟨ha,xa⟩ := mem_filter.mp ha
        obtain ⟨hb,xb⟩ := mem_filter.mp hb
        exact unique x hx a ha b hb xa xb
      · omega
    have hd : (∑ x ∈ K, degOn G A x) ≤ degOn F (insert z K) z := by
      apply sites.trans
      apply card_le_card
      intro x hx
      obtain ⟨h,hpos⟩ := mem_filter.mp hx
      obtain ⟨y,hy⟩ := card_pos.mp hpos
      exact mem_filter.mpr ⟨mem_insert_of_mem h,contract_adj_hub.mpr
        ⟨fun eq => out (eq ▸ h),h,y,mem_filter.mp hy⟩⟩
    have cost : deficit F (insert z K) ≤ 2 := by
      unfold deficit
      rw [sum_insert out,add_comm]
      refine le_trans (Nat.add_le_add (sum_le_sum ?_) (Nat.sub_le_sub_left hd 3)) budget
      intro x hx
      exact Nat.sub_le_sub_left (degree_le_contract hz outside closed unique hx) 3
    have dy := small F (insert z K) (insert_nonempty _ _) ((card_insert_le _ _).trans size) cost
    rcases dy.openHub out with ⟨v,p,k,hp,hk,hl,hi⟩ |
        ⟨x,y,p,k,ne,hx,hy,hp,hi,hk,hl⟩
    · have ed := internal_edges out p hi
      apply (avoid z hz _).elim
      exact ⟨v,p.transfer G ed,k,hp.transfer ed,hk,by rwa [Walk.length_transfer],
        by rw [Walk.support_transfer]; exact fun w h => mem_insert_of_mem (hi w h)⟩
    obtain ⟨_,_,a,ha,xa⟩ := contract_adj_hub.mp hx
    obtain ⟨_,_,b,hb,yb⟩ := contract_adj_hub.mp hy.symm
    have ed := internal_edges out p hi
    exact from_inside dis avoid ha hb xa yb (p.transfer G ed) (hp.transfer ed)
      (by rwa [Walk.support_transfer]) (fun h => (ne h).elim) (by omega : 1 ≤ k)
      (by rwa [Walk.length_transfer])
  · push Not at unique
    obtain ⟨x,hx,a,ha,b,hb,xa,xb,ab⟩ := unique
    exact from_inside dis avoid ha hb xa xb .nil (by simp) (by simpa using hx)
      (fun _ => ab) (by decide : 1 ≤ 1) (by simp)

end OzzyReturn
