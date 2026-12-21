import ThetaParallel

/-! Exact Packet 042 theta and its conditional consequences.
The finite cubic bounds below remain explicit parameters. -/
namespace Erdos64.ControlTheta16

-- Bit j in row i records adjacency to the earlier vertex j.
-- check_control_theta.py compares this literal with all 159 input edges.
def lower : List Nat := [
  0, 0, 0, 0, 0, 16, 0, 4,
  0, 320, 704, 288, 2432, 0, 8194, 24640,
  32, 65538, 204800, 0, 0, 0, 0, 0,
  1, 0, 0, 100663296, 169869312, 83886080, 606076928, 0,
  2155872256, 6476005376, 16777216, 17188257792, 53687091200, 0, 8388608, 0,
  549756338176, 1924145348608, 687194767360, 4810363371520, 0, 17592190238720, 52913997086720, 4194304,
  140737488879616, 439804651110400, 0, 2097152, 0, 5629499534213120, 12384898975268864, 4503599628419072,
  42784196460019712, 1048576, 4194304, 0, 864691128455135232, 1730508156817113088, 432345564227567616, 5332261958806667264,
  1048576, 0, 0, 92233720368547758080, 221360928884514619396, 36893488147419103232, 664082786653543858176, 1770887431076116955140,
  8, 0, 4759259971017064316928, 28371092385365290385408, 14167099448608935641088, 85021043435727323398144, 524288, 0,
  0, 1208925819614629174706192, 3929008913747544817795072, 604462909807314587353088, 9671406556917033397649424, 30223145490365729367654400, 8, 0,
  232113757366008801543585792, 464529746186921260380848128, 77975715365143581768548352, 1393287007105860123848867840, 0, 8, 0, 24758800785707605497982484480,
  54469361728556732095561465856, 19807040628566084398385987585, 188166885971377801784666882048, 1, 2, 0, 3802951800684688204490109616128, 7610855361526517930079815729152,
  1901475900342344102245054808064, 23451536104222243927689009299456]

def arc (i j : Fin 106) : Bool := (lower.getD i.val 0).testBit j.val

def base : SimpleGraph (Fin 106) where
  Adj i j := i ≠ j ∧ (arc i j = true ∨ arc j i = true)
  symm := ⟨fun _ _ h => ⟨Ne.symm h.1, h.2.symm⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

instance : DecidableRel base.Adj := fun i j =>
  inferInstanceAs (Decidable (i ≠ j ∧ (arc i j = true ∨ arc j i = true)))

def branch (i : Fin 2) : Fin 106 := if i = 0 then 0 else 2

def arms : List (List (Fin 106)) := [
  [0,24,29,26,27,25,28,21,51,56,55,20,64,67,66,68,2],
  [0,99,104,100,1,14,13,18,16,5,11,8,9,6,10,7,2],
  [0,97,94,95,92,96,93,3,72,76,73,75,74,65,69,71,2]]

def path (e : Fin 3) (j : Nat) : Fin 106 := (arms.getD e.val []).getD j 0

set_option maxHeartbeats 4000000 in
theorem certificate : FiniteThetaCertificate base 16 branch path where
  length_pos := by decide
  branch_injective := by decide
  start := by decide
  finish := by decide
  path_adj := by decide
  path_inj := by decide
  interior_avoids := by decide
  interior_separation := by decide

def theta : UniformTheta base 16 := certificate.toUniform

def Target {V : Type} (G : SimpleGraph V) (cap : Nat) : Prop :=
  ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length ≤ cap ∧ ∃ k : Nat, p.length = 2 ^ k

/-- Only the bipartite, cubic specialization of a finite theorem is needed. -/
def Bound (order cap : Nat) : Prop :=
  ∀ {d : Nat}, 1 ≤ d → 2 * d ≤ order →
    ∀ (G : SimpleGraph (Fin 2 × Fin d)) [DecidableRel G.Adj],
    (∀ u, G.degree u = 3) → (∀ u v, G.Adj u v → u.1 ≠ v.1) → Target G cap

theorem transfer {d order cap : Nat} (bound : Bound order cap) (hcap : 2 ≤ cap)
    (hd : 1 ≤ d) (hsize : 2 * d ≤ order) (C : PermutationCover base (Fin d)) :
    Target C.graph (cap * 16) := by
  classical
  let T := theta.labels C
  by_cases sep : ThetaCover.Separated T
  · have bip : ∀ u v, (ThetaCover.graph T).Adj u v → u.1 ≠ v.1 := by
      rintro ⟨a, s⟩ v ⟨e, rfl⟩
      fin_cases a <;> simp
    obtain ⟨v, p, hp, hlen, k, hk⟩ :=
      bound hd hsize (ThetaCover.graph T) (ThetaCover.degree_eq_three T sep) bip
    obtain ⟨w, q, hq, heq⟩ := theta.cycle_lifts C (CycleSequence.ofWalk p hp)
    refine ⟨w, q, hq, heq.le.trans (Nat.mul_le_mul_right 16 hlen), k+4, ?_⟩
    rw [heq, hk, pow_add]
    rfl
  · obtain ⟨v, p, hp, hlen⟩ := theta.cycle_of_not_separated C sep (by decide)
    exact ⟨v, p, hp, by omega, 5, hlen⟩

theorem through32 (devine : Bound 64 64) {d : Nat} (hd : 1 ≤ d) (hu : d ≤ 32)
    (C : PermutationCover base (Fin d)) : Target C.graph 1024 :=
  transfer devine (by decide) hd (by omega) C

theorem through34 (zhuge : Bound 68 16) {d : Nat} (hd : 1 ≤ d) (hu : d ≤ 34)
    (C : PermutationCover base (Fin d)) : Target C.graph 256 :=
  transfer zhuge (by decide) hd (by omega) C

theorem through39 (finite : Bound 78 16) {d : Nat} (hd : 1 ≤ d) (hu : d ≤ 39)
    (C : PermutationCover base (Fin d)) : Target C.graph 256 :=
  transfer finite (by decide) hd (by omega) C

#print axioms certificate
#print axioms UniformTheta.interior_endpoints
#print axioms through32
#print axioms through34
#print axioms through39
end Erdos64.ControlTheta16
