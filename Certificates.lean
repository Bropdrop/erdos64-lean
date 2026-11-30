module

public import Std

@[expose] public section

/-!
# Exact subdivision certificates for four 24-vertex Erdős 64 bases

This file is generated from the census edge lists and the saved subdivision
witnesses. Every theorem below is proved by ordinary `decide`: the Lean kernel
checks the finite calculation. There are no proof placeholders, imported
unproved claims, or calls to native_decide.

`ValidSubdivision` states the graph-theoretic content explicitly: every listed
path is a simple graph path of the prescribed length, its endpoints are the
specified kernel edge, all path interiors avoid the branches, and interiors
are pairwise disjoint. A K4 certificate uses all six pairs of four branches.
The theta certificate uses three paths between two branches.

These certificates establish subdivisions in the four input graphs. On their
own, they make no universal claim about covers; the generic lifting argument
and any finite-graph cycle theorem are separate mathematical obligations.
-/

set_option maxRecDepth 100000
set_option maxHeartbeats 4000000

namespace Erdos64.Cert

abbrev EdgeList := List (Nat × Nat)

/-- Undirected adjacency induced by the stored (once-per-edge) edge list. -/
def Adj (edges : EdgeList) (u v : Nat) : Prop :=
  (u, v) ∈ edges ∨ (v, u) ∈ edges

instance (edges : EdgeList) (u v : Nat) : Decidable (Adj edges u v) :=
  inferInstanceAs (Decidable ((u, v) ∈ edges ∨ (v, u) ∈ edges))

/-- Interior vertices of a path, with its two endpoints removed. -/
def interior (p : List Nat) : List Nat := p.tail.dropLast

/-- Endpoint pair. Valid paths here are nonempty, so defaults are unused. -/
def endpoints (p : List Nat) : Nat × Nat := (p.headD 0, p.getLastD 0)

/-- Every unordered pair, in the order induced by the branch list. -/
def completePairs : List Nat → EdgeList
  | [] => []
  | b :: bs => bs.map (fun c => (b, c)) ++ completePairs bs

/-- A simple path with exactly `L` edges in the 24-vertex base graph. -/
def ValidPath (edges : EdgeList) (L : Nat) (p : List Nat) : Prop :=
  p.length = L + 1 ∧
  p.Nodup ∧
  (∀ v ∈ p, v < 24) ∧
  (∀ e ∈ p.zip p.tail, Adj edges e.1 e.2)

instance (edges : EdgeList) (L : Nat) (p : List Nat) :
    Decidable (ValidPath edges L p) := by
  unfold ValidPath
  infer_instance

/-- A uniform subdivision of the explicit kernel edge list. The repeated
kernel edges of a theta graph are allowed; path interiors remain disjoint. -/
def ValidSubdivision (edges : EdgeList) (L : Nat) (branches : List Nat)
    (kernelEdges : EdgeList) (paths : List (List Nat)) : Prop :=
  0 < L ∧
  branches.Nodup ∧
  (∀ b ∈ branches, b < 24) ∧
  paths.map endpoints = kernelEdges ∧
  (∀ p ∈ paths, ValidPath edges L p) ∧
  (∀ p ∈ paths, ∀ v ∈ interior p, v ∉ branches) ∧
  (paths.flatMap interior).Nodup

instance (edges : EdgeList) (L : Nat) (branches : List Nat)
    (kernelEdges : EdgeList) (paths : List (List Nat)) :
    Decidable (ValidSubdivision edges L branches kernelEdges paths) := by
  unfold ValidSubdivision
  infer_instance

/-- The edge file describes a simple cubic graph on exactly `Fin 24`.
The vertex type fixes all 24 vertices, including any not mentioned in an edge. -/
def SimpleCubic24 (edges : EdgeList) : Prop :=
  edges.Nodup ∧
  (∀ e ∈ edges, e.1 < e.2 ∧ e.2 < 24) ∧
  (∀ v ∈ List.range 24,
    ((List.range 24).filter (fun w => decide (Adj edges v w))).length = 3)

instance (edges : EdgeList) : Decidable (SimpleCubic24 edges) := by
  unfold SimpleCubic24
  infer_instance

-- Input: named_target_scan/base0.json
-- SHA256: f25a1ccabd9237a2941d737e219fefb27c514793add307d4ed92c8ca4f383750
def base0 : EdgeList :=
  [(0, 9), (1, 10), (2, 11), (3, 12), (4, 12), (3, 13), (5, 13), (6, 14), (7, 14), (0, 15), (3, 15), (12, 15), (0, 16), (4, 16), (5, 16), (1, 17), (5, 17), (8, 17), (8, 18), (10, 18), (13, 18), (1, 19), (2, 19), (10, 19), (2, 20), (6, 20), (8, 20), (6, 21), (9, 21), (11, 21), (4, 22), (7, 22), (9, 22), (7, 23), (11, 23), (14, 23)]

theorem base0_simple_cubic : SimpleCubic24 base0 := by decide

-- Input: named_target_scan/base1.json
-- SHA256: 7b68f0a5b61af35b0a86daaece850058bb236324cd3756bce6882341ca1a36ed
def base1 : EdgeList :=
  [(0, 9), (1, 10), (2, 11), (3, 12), (4, 12), (3, 13), (5, 13), (6, 14), (7, 14), (0, 15), (6, 15), (12, 15), (1, 16), (6, 16), (8, 16), (3, 17), (7, 17), (8, 17), (4, 18), (9, 18), (14, 18), (4, 19), (5, 19), (8, 19), (0, 20), (2, 20), (9, 20), (5, 21), (11, 21), (13, 21), (2, 22), (10, 22), (11, 22), (1, 23), (7, 23), (10, 23)]

theorem base1_simple_cubic : SimpleCubic24 base1 := by decide

-- Input: named_target_scan/base2.json
-- SHA256: 68197a77a0d13906215722aa262c33f1e0c198c69d5bc19ee9dcc867e159b91f
def base2 : EdgeList :=
  [(0, 8), (1, 9), (2, 10), (3, 11), (4, 12), (0, 13), (5, 13), (5, 14), (6, 14), (0, 15), (1, 15), (13, 15), (5, 16), (7, 16), (8, 16), (1, 17), (2, 17), (9, 17), (3, 18), (9, 18), (11, 18), (3, 19), (6, 19), (7, 19), (4, 20), (7, 20), (11, 20), (6, 21), (10, 21), (14, 21), (2, 22), (10, 22), (12, 22), (4, 23), (8, 23), (12, 23)]

theorem base2_simple_cubic : SimpleCubic24 base2 := by decide

-- Input: named_target_scan/base3.json
-- SHA256: cb80bd0c2474089b7f1585d485187c1bf382c387ea58269204ea3c8826e82a25
def base3 : EdgeList :=
  [(0, 7), (1, 8), (2, 9), (3, 10), (4, 11), (5, 12), (6, 13), (0, 14), (7, 14), (0, 15), (1, 15), (8, 15), (1, 16), (2, 16), (7, 16), (2, 17), (3, 17), (9, 17), (3, 18), (4, 18), (10, 18), (4, 19), (8, 19), (11, 19), (5, 20), (9, 20), (10, 20), (5, 21), (6, 21), (12, 21), (12, 22), (13, 22), (14, 22), (6, 23), (11, 23), (13, 23)]

theorem base3_simple_cubic : SimpleCubic24 base3 := by decide

-- Theta witness source SHA256: c3f60ab7452a06bd7c36caf0541990a94f9fa02e539d5c5c42bf96a942f78998
def base0Branches : List Nat := [0, 19]

def base0Paths : List (List Nat) :=
  [
    [0, 9, 21, 6, 20, 8, 18, 10, 19],
    [0, 15, 12, 3, 13, 5, 17, 1, 19],
    [0, 16, 4, 22, 7, 23, 11, 2, 19]]

theorem base0_theta8 :
    ValidSubdivision base0 8 base0Branches (List.replicate 3 (0, 19)) base0Paths := by
  decide

theorem base0_theta_dimensions :
    base0Branches.length = 2 ∧ base0Paths.length = 3 ∧
    (base0Paths.flatMap interior).length = 21 := by decide

-- K4 witness source SHA256: 8576934692b5db68fb039e044d954d2d063fccf504999febb41c47727353ffcb

def base1Branches : List Nat := [2, 3, 16, 18]

def base1Paths : List (List Nat) :=
  [
    [2, 11, 21, 13, 3],
    [2, 22, 10, 1, 16],
    [2, 20, 0, 9, 18],
    [3, 12, 15, 6, 16],
    [3, 17, 7, 14, 18],
    [16, 8, 19, 4, 18]]

theorem base1_k4_length4 :
    base1Branches.length = 4 ∧
    ValidSubdivision base1 4 base1Branches (completePairs base1Branches) base1Paths := by
  decide

theorem base1_k4_dimensions :
    base1Paths.length = 6 ∧
    (base1Paths.flatMap interior).length = 18 := by decide

def base2Branches : List Nat := [1, 5, 12, 19]

def base2Paths : List (List Nat) :=
  [
    [1, 15, 0, 13, 5],
    [1, 17, 2, 22, 12],
    [1, 9, 18, 3, 19],
    [5, 16, 8, 23, 12],
    [5, 14, 21, 6, 19],
    [12, 4, 20, 7, 19]]

theorem base2_k4_length4 :
    base2Branches.length = 4 ∧
    ValidSubdivision base2 4 base2Branches (completePairs base2Branches) base2Paths := by
  decide

theorem base2_k4_dimensions :
    base2Paths.length = 6 ∧
    (base2Paths.flatMap interior).length = 18 := by decide

def base3Branches : List Nat := [0, 4, 17, 21]

def base3Paths : List (List Nat) :=
  [
    [0, 15, 8, 19, 4],
    [0, 7, 16, 2, 17],
    [0, 14, 22, 12, 21],
    [4, 18, 10, 3, 17],
    [4, 11, 23, 6, 21],
    [17, 9, 20, 5, 21]]

theorem base3_k4_length4 :
    base3Branches.length = 4 ∧
    ValidSubdivision base3 4 base3Branches (completePairs base3Branches) base3Paths := by
  decide

theorem base3_k4_dimensions :
    base3Paths.length = 6 ∧
    (base3Paths.flatMap interior).length = 18 := by decide

/-- The four stored graphs, in public-census order. -/
def bases : List EdgeList := [base0, base1, base2, base3]

theorem four_simple_cubic_bases :
    bases.length = 4 ∧ ∀ edges ∈ bases, SimpleCubic24 edges := by decide

end Erdos64.Cert

-- These commands report the assumptions of the checked certificate theorems.
#print axioms Erdos64.Cert.base0_theta8
#print axioms Erdos64.Cert.base1_k4_length4
#print axioms Erdos64.Cert.base2_k4_length4
#print axioms Erdos64.Cert.base3_k4_length4
#print axioms Erdos64.Cert.four_simple_cubic_bases
