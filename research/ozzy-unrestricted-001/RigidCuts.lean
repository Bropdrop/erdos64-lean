import Std

/-! The two finite bridge exclusions of RIGID.md.
An edge variable e_i is 1 for a used edge i to i+1 cyclically, else 0.
The equalities follow from degree two at each used site, counting the
incoming wire or the outgoing bridge. At either terminal the two incident
cycle edges are both used or both absent. The last two hypotheses in each
lemma are connectivity across explicit cuts containing a mandatory wire.
The final site equation on either side is redundant and is omitted.
The derivation from the graph and the amplification argument are written. -/

namespace OzzyRigid

/-- Neither of the cuts {6,..,11} and {0,1,5,..,11} contains the root.
Each has a mandatory wire and no crossing wire. -/
theorem left (a b c d e f g h i j k l : Nat)
    (v0 : l = a) (v1 : a+b = 1) (v2 : b+c = 1) (v3 : c+d = 1)
    (v4 : d = e) (v5 : e+f = 1) (v6 : f+g = 1) (v7 : g+h = 1)
    (v8 : h+i = 1) (v9 : i+j = 1) (v10 : j+k = 1)
    (cut1 : 0 < f+l) (cut2 : 0 < b+e) : False := by
  omega

/-- The two cuts are {1,2,5,6,7,8} and {4,5,8,9}. -/
theorem right (a b c d e f g h i j : Nat)
    (v0 : j+a = 1) (v1 : a+b = 1) (v2 : b+c = 1) (v3 : c+d = 1)
    (v4 : d+e = 1) (v5 : e+f = 1) (v6 : f+g = 1) (v7 : g+h = 1)
    (v8 : h+i = 1)
    (cut1 : 0 < a+c+e+i) (cut2 : 0 < d+f+h+j) : False := by
  omega

end OzzyRigid
