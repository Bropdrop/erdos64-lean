module

import all Certificates
import all CycleTransfer
import all GraphCover
import all FiniteModel
import all K4Cover
import all ThetaCover
import all K4Lift
import all ThetaLift
import all ThetaParallel
import all Rule30RelationalCore
import all Rule30Bridge
import all GraphCoverExamples
import all Main
import all Minimality
import all Erdos64.Translation
import all Erdos64.AbelianGauge
import all Erdos64.AbelianCover
import all Erdos64.AbelianSubdivision
import all Erdos64.Reflection
import all Erdos64.ReflectionCycles
import all Erdos64.StarEmbedding
import all Erdos64.AffineCover
import all Erdos64.AffineSubdivision
import all Erdos64.SolvablePrime
import all Erdos64.PrimeCover
import all Erdos64.GroupReflection
import all Erdos64.SignedCover
import all Erdos64.DerangementCover
import all Erdos64.InvolutionCover
import all Erdos64.CommonInvolution
import all Erdos64.EvenAction
import all Erdos64.EvenCover
import all Erdos64.EvenOrbit
import all Erdos64.CentralSquare
import all Erdos64.DyadicLift
import all Erdos64.CycleCut
import all Erdos64.PairRing
import all Erdos64.MatchingQuotient
import all Erdos64.MatchingLift
import all Erdos64.MatchingObstruction
import all Erdos64.MatchingBoundary
import all Erdos64.StarContraction
import all Erdos64.PairIdentification
import all Erdos64.CutPacking
import all Erdos64.LayerSelection
import all Erdos64.SimultaneousCuts
import all Erdos64.Contraction
import all Erdos64.PathIntersection
import all Erdos64.PathFan
import all Erdos64.PathTurns
import all Erdos64.TwoCut
import all Erdos64.ShoreSpectrum
import all Erdos64.RunBound
import all Erdos64.BoundaryPath
import all Erdos64.TerminalEdge
import all Erdos64.PathInvariants
import all Erdos64.Separator
import all Erdos64.SeparatorPair
import all Erdos64.JointWitness
import all Erdos64.TerminalDeficit
import all Erdos64.TerminalChoice
import all Erdos64.TerminalCut
import all Erdos64.ResidualCapture
import all Erdos64.TerminalCapture
import all Erdos64.ResidualInvariants
import all Erdos64.EvenDeletion
import all Erdos64.TurnExpansion
import all Erdos64.DetourExpansion
import all Erdos64.TriangleDegree
import all Erdos64.TerminalOpening
import all Erdos64.TriangleReduction
import all Erdos64.VariableRing
import all Erdos64.PentagonArcs
import all Erdos64.PentagonSum
import all Erdos64.PentagonExpansion
import all Erdos64.PentagonFactor
import all Erdos64.PentagonTrace
import all Erdos64.PeriodicCount
import all Erdos64.PeriodicSum
import all Erdos64.ThirdSum
import all Erdos64.TraceSuffix
import all Erdos64.BundleSquare
import all Erdos64.NoTwo
import all Erdos64.NearExit
import all Erdos64.FarExit
import all Erdos64.PentagonCover
import all Erdos64.RouteRing
import all Erdos64.RouteArithmetic
import all Erdos64.RouteChoice
import all Erdos64.ParitySelection
import all Erdos64.ParityTrim
import all Erdos64.ParityDegree
import all Erdos64.ParityLift
import all Erdos64.ParityReduction
import all Erdos64.DyadicSubset
import all Erdos64.HalfResidue
import all Erdos64.DetourRing
import all Erdos64.OddDescent
import all Erdos64.SignedDetours
import all Erdos64.ContactStar
import all Erdos64.ContactSplit
import all Erdos64.ContactTriangle
import all Erdos64.TurnSums
import all Erdos64.ExteriorBarrier
import all Erdos64.TurnFan
import all Erdos64.JointExit
import all Erdos64.DecagonSwitch
import all Erdos64.FaceSelection
import all Erdos64.OddJoins
import all Erdos64.JoinResidues
import all Erdos64.MarkSelection
import all Erdos64.DoubleReturn
import all Erdos64.TerminalIdentity
import all Erdos64.TerminalSeries
import all Erdos64.DyadicSpacing
import all Erdos64.TerminalSumset
import all Erdos64.IntervalChain
import all Erdos64.BridgeReturns
import all Erdos64.TwoBridges
import all Erdos64.ContactTree
import all Erdos64.MixedIntervals
import all Erdos64.CollapseContacts
import all Erdos64.Placement
import all Erdos64.BoundaryLift
import all Erdos64.CapPlacement
import all Erdos64.BlockCosts
import all Erdos64.PassageScale
import all Erdos64.CircuitCosts
import all Erdos64.ExteriorTest
import all Erdos64.ShiftedCycles
import all Erdos64.MinorLengths
import all Erdos64.TerminalPacking
import all Erdos64.LinkPacking
import all Erdos64.RimPacking
public import Lean.Util.CollectAxioms

@[expose] public section

/-!
# Reproducible assumption audit

The finite-sheet existence theorems take `CubicBound48` as an explicit
parameter. It is deliberately printed below: an axiom dependency list does
not list theorem parameters, so that list alone is not a completeness claim.

The command at the end audits every kernel declaration belonging to every
project proof module, including private helpers and generated declarations.
Only Lean's three standard foundational axioms are permitted. No new axiom
is introduced by this audit or by the mathematical modules.
-/

#print Erdos64.CubicBound48
#check Erdos64.HasTargetCycle
#check Erdos64.up_to_twelve_sheet_census_covers
#check Erdos64.eight_sheet_census_covers
#check Erdos64.base0_cover_target
#check Erdos64.base1_cover_target
#check Erdos64.base2_cover_target
#check Erdos64.base3_cover_target
#check Erdos64.census_cover_not_cubic_order_minimal
#check Erdos64.census_cover_not_counterexample_order_minimal
#check Erdos64.Translation.exists_short_cycle
#check Erdos64.K4Cover.AbelianMonodromy
#check Erdos64.K4Cover.exists_short_cycle_of_abelian
#check Erdos64.K4Cover.hasDyadicCycle_of_abelian
#check Erdos64.UniformK4.exists_scaled_cycle_of_abelian
#check Erdos64.UniformK4.hasTargetCycle_of_abelian
#check Erdos64.base1_cover_abelian
#check Erdos64.base2_cover_abelian
#check Erdos64.base3_cover_abelian

#print Erdos64.K4Cover.AffineMonodromy
#check Erdos64.Reflection.word_nodup_iff
#check Erdos64.Reflection.bad_starts
#check Erdos64.StarEmbedding.square_multipliers
#check Erdos64.K4Cover.exists_short_cycle_of_affine_subset
#check Erdos64.K4Cover.exists_short_cycle_of_affine
#check Erdos64.UniformK4.exists_scaled_cycle_of_affine
#check Erdos64.UniformK4.hasTargetCycle_of_affine
#check Erdos64.base1_cover_affine
#check Erdos64.base2_cover_affine
#check Erdos64.base3_cover_affine
#check Erdos64.SolvablePrime.exists_affine
#check Erdos64.K4Cover.connected_iff_transitive
#check Erdos64.K4Cover.exists_short_cycle_of_solvable_prime
#print Erdos64.K4Cover.SignedMonodromy
#print Erdos64.K4Cover.CommutingDerangements
#print Erdos64.K4Cover.EvenMonodromy
#print Erdos64.K4Cover.nonStar
#print Erdos64.EvenAction.pairs
#check Erdos64.K4Cover.exists_short_cycle_of_signed
#check Erdos64.K4Cover.exists_short_cycle_of_commuting_derangements
#check Erdos64.StarHexagon.shortCycle
#check Erdos64.K4Cover.exists_short_cycle_of_twoCycle
#check Erdos64.K4Cover.exists_short_cycle_of_involutions
#check Erdos64.StarEmbedding.common_involution
#check Erdos64.EvenAction.short_orbit
#check Erdos64.K4Cover.exists_short_cycle_of_even
#check Erdos64.K4Cover.exists_short_cycle_of_central_square
#check Erdos64.StarEmbedding.central_square
#print Erdos64.PermutationCover.DyadicReturns
#check Erdos64.PermutationCover.cycle_of_period
#check Erdos64.PermutationCover.cycle_lifts
#check Erdos64.PermutationCover.hasDyadicCycle_of_dyadicReturns
#check Erdos64.PermutationCover.hasDyadicCycle_of_order
#check Erdos64.PermutationCover.hasDyadicCycle_double
#check Erdos64.PermutationCover.not_counterexampleOrderMinimal
#print axioms Erdos64.up_to_twelve_sheet_census_covers
#print axioms Erdos64.eight_sheet_census_covers
#print axioms Erdos64.base0_cover_target
#print axioms Erdos64.base1_cover_target
#print axioms Erdos64.base2_cover_target
#print axioms Erdos64.base3_cover_target
#print axioms Erdos64.UniformK4.hasTargetCycle_of_small
#print axioms Erdos64.UniformTheta.cycle_of_not_separated
#print axioms Erdos64.census_cover_not_cubic_order_minimal
#print axioms Erdos64.CounterexampleOrderMinimal.cubicOrderMinimal
#print axioms Erdos64.census_cover_not_counterexample_order_minimal
#print axioms Erdos64.Cert.base0_theta8
#print axioms Erdos64.Cert.base1_k4_length4
#print axioms Erdos64.Cert.base2_k4_length4
#print axioms Erdos64.Cert.base3_k4_length4
#print axioms Erdos64.base0Theta8
#print axioms Erdos64.base1K4
#print axioms Erdos64.base2K4
#print axioms Erdos64.base3K4
#print axioms Erdos64.PermutationCover.ofForward_graph_eq
#print axioms Erdos64.PermutationCover.eight_sheet_order
#print axioms Erdos64.PermutationCover.liftPath_relation_certificate
#print axioms Erdos64.PermutationCover.concatenate_relation_certificates
#print axioms Erdos64.PermutationCover.repeated_word_relation
#print axioms Erdos64.Translation.exists_short_cycle
#print axioms Erdos64.K4Cover.exists_short_cycle_of_abelian
#print axioms Erdos64.K4Cover.hasDyadicCycle_of_abelian
#print axioms Erdos64.UniformK4.exists_scaled_cycle_of_abelian
#print axioms Erdos64.UniformK4.hasDyadicCycle_of_abelian
#print axioms Erdos64.UniformK4.hasTargetCycle_of_abelian
#print axioms Erdos64.base1_cover_abelian
#print axioms Erdos64.base2_cover_abelian
#print axioms Erdos64.base3_cover_abelian

#print axioms Erdos64.Reflection.word_nodup_iff
#print axioms Erdos64.Reflection.bad_starts
#print axioms Erdos64.StarEmbedding.square_multipliers
#print axioms Erdos64.K4Cover.exists_short_cycle_of_affine_subset
#print axioms Erdos64.K4Cover.exists_short_cycle_of_affine
#print axioms Erdos64.UniformK4.exists_scaled_cycle_of_affine
#print axioms Erdos64.UniformK4.hasTargetCycle_of_affine
#print axioms Erdos64.base1_cover_affine
#print axioms Erdos64.base2_cover_affine
#print axioms Erdos64.base3_cover_affine
#print axioms Erdos64.SolvablePrime.exists_affine
#print axioms Erdos64.K4Cover.connected_iff_transitive
#print axioms Erdos64.K4Cover.exists_short_cycle_of_solvable_prime
#print axioms Erdos64.K4Cover.exists_short_cycle_of_signed
#print axioms Erdos64.K4Cover.exists_short_cycle_of_commuting_derangements
#print axioms Erdos64.StarHexagon.shortCycle
#print axioms Erdos64.K4Cover.exists_short_cycle_of_twoCycle
#print axioms Erdos64.K4Cover.exists_short_cycle_of_involutions
#print axioms Erdos64.StarEmbedding.common_involution
#print axioms Erdos64.EvenAction.short_orbit
#print axioms Erdos64.K4Cover.exists_short_cycle_of_even
#print axioms Erdos64.K4Cover.exists_short_cycle_of_central_square
#print axioms Erdos64.StarEmbedding.central_square
#print axioms Erdos64.PermutationCover.cycle_of_period
#print axioms Erdos64.PermutationCover.cycle_lifts
#print axioms Erdos64.PermutationCover.hasDyadicCycle_of_dyadicReturns
#print axioms Erdos64.PermutationCover.hasDyadicCycle_of_order
#print axioms Erdos64.PermutationCover.hasDyadicCycle_double
#print axioms Erdos64.PermutationCover.not_counterexampleOrderMinimal

#print Erdos64.CounterexampleOrderMinimal
#print Erdos64.AdmissibleMatching
#print Erdos64.dyadicGap
#print Erdos64.matchedEdges
#print Erdos64.GapWitness
#print Erdos64.NoMatchingChord
#print Erdos64.HasEscapingMatching
#print Erdos64.CutFamily
#print Erdos64.CutFamily.Realized
#check Erdos64.commonNeighbor_unique_of_no_dyadic
#check Erdos64.AdmissibleMatching.quotient_cycle
#check Erdos64.PairRing.count
#check Erdos64.PairRing.noChord
#check Erdos64.selectedSteps_even
#check Erdos64.selectedSteps_all
#check Erdos64.AdmissibleMatching.gap
#check Erdos64.AdmissibleMatching.cycle_gap
#check Erdos64.AdmissibleMatching.even_gap
#check Erdos64.no_escapingMatching
#check Erdos64.AdmissibleMatching.exists_of_cycle
#check Erdos64.cubic_even_witness
#check Erdos64.CounterexampleOrderMinimal.clean_cycle_through_add_two
#check Erdos64.CounterexampleOrderMinimal.dyadic_path
#check Erdos64.CounterexampleOrderMinimal.dyadic_path_between_neighbors
#check Erdos64.affine_cover_card
#check Erdos64.layer_bound
#check Erdos64.layer_escape
#check Erdos64.layer_representatives
#check Erdos64.CutFamily.union_matching
#check Erdos64.CutFamily.escape
#check Erdos64.CutFamily.representatives
#check Erdos64.contraction_invariants
#print Erdos64.TwoCut
#print Erdos64.shoreLengths
#print Erdos64.linkSums
#print Erdos64.InRun
#print Erdos64.endpointTurns
#print Erdos64.SharedTurnCoordinate
#print Erdos64.OppositeTurns
#check Erdos64.path_conflict
#print axioms Erdos64.path_conflict
#check Erdos64.no_dyadic_iff_path_conflict
#print axioms Erdos64.no_dyadic_iff_path_conflict
#check Erdos64.dyadic_path_fan_pairwise
#print axioms Erdos64.dyadic_path_fan_pairwise
#check Erdos64.complementary_turns
#print axioms Erdos64.complementary_turns
#check Erdos64.complementary_turns_of_three
#print axioms Erdos64.complementary_turns_of_three
#check Erdos64.complementary_turns_of_no_double
#print axioms Erdos64.complementary_turns_of_no_double
#check Erdos64.OppositeTurns.short_cycle
#print axioms Erdos64.OppositeTurns.short_cycle
#check Erdos64.TwoCut.extract
#print axioms Erdos64.TwoCut.extract
#check Erdos64.TwoCut.spectrum
#print axioms Erdos64.TwoCut.spectrum
#check Erdos64.TwoCut.escape
#print axioms Erdos64.TwoCut.escape
#check Erdos64.InRun.one_power
#print axioms Erdos64.InRun.one_power
#check Erdos64.InRun.two_splits
#print axioms Erdos64.InRun.two_splits
#check Erdos64.CounterexampleOrderMinimal.prescribed_boundary_path
#print axioms Erdos64.CounterexampleOrderMinimal.prescribed_boundary_path
#check Erdos64.CounterexampleOrderMinimal.two_terminal_paths
#print axioms Erdos64.CounterexampleOrderMinimal.two_terminal_paths
#check Erdos64.CounterexampleOrderMinimal.terminal_path_add_one
#print axioms Erdos64.CounterexampleOrderMinimal.terminal_path_add_one
#check Erdos64.CounterexampleOrderMinimal.no_bipartite_two_terminals
#print axioms Erdos64.CounterexampleOrderMinimal.no_bipartite_two_terminals
#print Erdos64.Separator.insideDegree
#print Erdos64.Separator.inducedDeficit
#check Erdos64.Separator.separator_deficit
#check Erdos64.Separator.separator_count
#check Erdos64.Separator.component_hits_terminal
#check Erdos64.Separator.complete_connected
#check Erdos64.Separator.three_connected
#check Erdos64.Separator.terminals_separated
#print axioms Erdos64.Separator.complete_connected
#check Erdos64.path_invariants
#print Erdos64.pentagonNear
#print Erdos64.PentagonSystem
#print Erdos64.PentagonRun
#print Erdos64.PentagonTrace
#check Erdos64.VariableRing.exists_isCycle_of_sum
#print axioms Erdos64.VariableRing.exists_isCycle_of_sum
#check Erdos64.PentagonRun.scaled
#print axioms Erdos64.PentagonRun.scaled
#check Erdos64.third_weights
#print axioms Erdos64.third_weights
#check Erdos64.PentagonTrace.bad
#print axioms Erdos64.PentagonTrace.bad
#check Erdos64.PentagonTrace.no_two
#print axioms Erdos64.PentagonTrace.no_two
#check Erdos64.PentagonTrace.forced_far
#print axioms Erdos64.PentagonTrace.forced_far
#check Erdos64.PentagonTrace.far_exit
#print axioms Erdos64.PentagonTrace.far_exit
#check Erdos64.PentagonSystem.linked
#print axioms Erdos64.PentagonSystem.linked
#check Erdos64.pentagon_cover
#print axioms Erdos64.pentagon_cover
#check Erdos64.pentagon_terminal_path
#print axioms Erdos64.pentagon_terminal_path

#print Erdos64.RouteRing
#print Erdos64.RouteRing.route
#check Erdos64.route_sum
#print axioms Erdos64.route_sum
#check Erdos64.RouteRing.realize
#print axioms Erdos64.RouteRing.realize
#check Erdos64.RouteRing.target
#print axioms Erdos64.RouteRing.target
#check Erdos64.RouteRing.force
#print axioms Erdos64.RouteRing.force
#check Erdos64.RouteRing.terminal
#print axioms Erdos64.RouteRing.terminal

#check Erdos64.parity_selection
#print axioms Erdos64.parity_selection
#check Erdos64.parity_trim
#print axioms Erdos64.parity_trim
#check Erdos64.parity_degree
#print axioms Erdos64.parity_degree
#check Erdos64.parity_lift
#print axioms Erdos64.parity_lift
#check Erdos64.parity_reduction
#print axioms Erdos64.parity_reduction
#check Erdos64.parity_terminal_path
#print axioms Erdos64.parity_terminal_path

#print Erdos64.DetourRing
#print Erdos64.DetourRing.arc
#check Erdos64.pentagon_turn_counts
#print axioms Erdos64.pentagon_turn_counts
#check Erdos64.pentagon_turn_cycle
#print axioms Erdos64.pentagon_turn_cycle
#check Erdos64.forced_overlap
#print axioms Erdos64.forced_overlap
#check Erdos64.joint_exit
#print axioms Erdos64.joint_exit
#check Erdos64.decagon_four
#print axioms Erdos64.decagon_four
#check Erdos64.decagon_eight
#print axioms Erdos64.decagon_eight
#check Erdos64.face_selection
#print axioms Erdos64.face_selection
#check Erdos64.face_obstruction
#print axioms Erdos64.face_obstruction
#check Erdos64.odd_joins_six
#print axioms Erdos64.odd_joins_six
#check Erdos64.odd_joins_residues
#print axioms Erdos64.odd_joins_residues
#check Erdos64.independent_marks
#print axioms Erdos64.independent_marks
#check Erdos64.three_mark_detours
#print axioms Erdos64.three_mark_detours
#check Erdos64.mark_return
#check Erdos64.double_return
#print axioms Erdos64.double_return
#check Erdos64.decagon_returns
#print axioms Erdos64.decagon_returns
#check Erdos64.terminal_identity
#print axioms Erdos64.terminal_identity
#check Erdos64.terminal_series
#print axioms Erdos64.terminal_series
#check Erdos64.terminal_series_cycle
#print axioms Erdos64.terminal_series_cycle
#check Erdos64.dyadic_spacing
#print axioms Erdos64.dyadic_spacing
#check Erdos64.dyadic_spacing_cycle
#print axioms Erdos64.dyadic_spacing_cycle
#check Erdos64.terminal_sumset_seed
#print axioms Erdos64.terminal_sumset_seed
#check Erdos64.terminal_sumset
#print axioms Erdos64.terminal_sumset
#check Erdos64.terminal_sumset_cycles
#print axioms Erdos64.terminal_sumset_cycles
#check Erdos64.interval_chain_cycle
#print axioms Erdos64.interval_chain_cycle
#check Erdos64.interval_chain_dyadic
#print axioms Erdos64.interval_chain_dyadic
#check Erdos64.interval_chain_gaps
#print axioms Erdos64.interval_chain_gaps
#check Erdos64.bridge_returns
#print axioms Erdos64.bridge_returns
#check Erdos64.bridge_cycles
#print axioms Erdos64.bridge_cycles
#check Erdos64.bridge_cycle_identity
#print axioms Erdos64.bridge_cycle_identity
#check Erdos64.two_bridges
#print axioms Erdos64.two_bridges
#check Erdos64.two_bridges_complement
#print axioms Erdos64.two_bridges_complement
#check Erdos64.contact_tree
#print axioms Erdos64.contact_tree
#check Erdos64.crossing_eight
#print axioms Erdos64.crossing_eight
#check Erdos64.mixed_interval_bound
#print axioms Erdos64.mixed_interval_bound
#check Erdos64.collapse_contacts
#print axioms Erdos64.collapse_contacts
#check Erdos64.placement_sums
#print axioms Erdos64.placement_sums
#check Erdos64.placement_subset
#print axioms Erdos64.placement_subset
#check Erdos64.placement
#print axioms Erdos64.placement
#check Erdos64.boundary_lift
#print axioms Erdos64.boundary_lift
#check Erdos64.boundary_deficit
#print axioms Erdos64.boundary_deficit
#check Erdos64.boundary_edges
#print axioms Erdos64.boundary_edges
#check Erdos64.cap_placement
#print axioms Erdos64.cap_placement
#check Erdos64.cap_dyadic
#print axioms Erdos64.cap_dyadic
#check Erdos64.block_costs
#print axioms Erdos64.block_costs
#check Erdos64.block_dyadic
#print axioms Erdos64.block_dyadic
#check Erdos64.passage_scale
#print axioms Erdos64.passage_scale
#check Erdos64.passage_scale_dyadic
#print axioms Erdos64.passage_scale_dyadic
#check Erdos64.circuit_reaches
#print axioms Erdos64.circuit_reaches
#check Erdos64.circuit_costs
#print axioms Erdos64.circuit_costs
#check Erdos64.circuit_dyadic
#print axioms Erdos64.circuit_dyadic
#check Erdos64.circuit_cost_ge_three
#print axioms Erdos64.circuit_cost_ge_three
#check Erdos64.circuit_joins
#print axioms Erdos64.circuit_joins
#check Erdos64.shifted_recombine
#print axioms Erdos64.shifted_recombine
#check Erdos64.shifted_conflict
#print axioms Erdos64.shifted_conflict
#check Erdos64.shifted_dyadic
#print axioms Erdos64.shifted_dyadic
#check Erdos64.shifted_cycles
#print axioms Erdos64.shifted_cycles
#check Erdos64.activeComponents
#check Erdos64.pathCapacity
#check Erdos64.terminal_component_cycle
#print axioms Erdos64.terminal_component_cycle
#check Erdos64.terminal_component_dyadic
#print axioms Erdos64.terminal_component_dyadic
#check Erdos64.terminal_path_packing
#print axioms Erdos64.terminal_path_packing
#check Erdos64.terminal_many_components
#print axioms Erdos64.terminal_many_components
#check Erdos64.rimGraph
#check Erdos64.rim_component_union
#print axioms Erdos64.rim_component_union
#check Erdos64.rim_component_double
#print axioms Erdos64.rim_component_double
#check Erdos64.rim_component_sum
#print axioms Erdos64.rim_component_sum
#check Erdos64.rim_component_choice
#print axioms Erdos64.rim_component_choice
#check Erdos64.rim_small_connected
#print axioms Erdos64.rim_small_connected
#check Erdos64.rim_adaptive_penalty
#print axioms Erdos64.rim_adaptive_penalty
#check Erdos64.rim_sum_sharp
#print axioms Erdos64.rim_sum_sharp
#check Erdos64.link_chain_dist
#print axioms Erdos64.link_chain_dist
#check Erdos64.link_chain_path
#print axioms Erdos64.link_chain_path
#check Erdos64.link_chain_packing
#print axioms Erdos64.link_chain_packing
#check Erdos64.link_chain_capacity
#print axioms Erdos64.link_chain_capacity
#check Erdos64.link_minor_path
#print axioms Erdos64.link_minor_path
#check Erdos64.link_minor_packing
#print axioms Erdos64.link_minor_packing
#check Erdos64.link_minor_capacity
#print axioms Erdos64.link_minor_capacity
#check Erdos64.minorRoutes
#check Erdos64.minor_two
#print axioms Erdos64.minor_two
#check Erdos64.minor_three
#print axioms Erdos64.minor_three
#check Erdos64.minor_two_dyadic
#print axioms Erdos64.minor_two_dyadic
#check Erdos64.minor_three_dyadic
#print axioms Erdos64.minor_three_dyadic
#check Erdos64.minor_routes
#print axioms Erdos64.minor_routes
#check Erdos64.exterior_test
#print axioms Erdos64.exterior_test
#check Erdos64.exterior_crossing
#print axioms Erdos64.exterior_crossing
#check Erdos64.exterior_domination
#print axioms Erdos64.exterior_domination
#check Erdos64.exterior_single_pair
#print axioms Erdos64.exterior_single_pair
#check Erdos64.exterior_B
#print axioms Erdos64.exterior_B
#check Erdos64.exterior_B_spectrum
#print axioms Erdos64.exterior_B_spectrum
#check Erdos64.exterior_B_safe
#print axioms Erdos64.exterior_B_safe
#check Erdos64.exterior_barrier
#print axioms Erdos64.exterior_barrier
#check Erdos64.exterior_packing
#print axioms Erdos64.exterior_packing
#check Erdos64.contact_star_path
#print axioms Erdos64.contact_star_path
#check Erdos64.contact_split_paths
#print axioms Erdos64.contact_split_paths
#check Erdos64.triangle_contact_pair
#print axioms Erdos64.triangle_contact_pair
#check Erdos64.triangle_contact_at
#print axioms Erdos64.triangle_contact_at
#check Erdos64.dyadic_subset
#print axioms Erdos64.dyadic_subset
#check Erdos64.full_residues
#print axioms Erdos64.full_residues
#check Erdos64.half_residue
#print axioms Erdos64.half_residue
#check Erdos64.DetourRing.realize
#print axioms Erdos64.DetourRing.realize
#check Erdos64.dyadic_of_small_factor
#print axioms Erdos64.dyadic_of_small_factor
#check Erdos64.DetourRing.choose_arcs
#print axioms Erdos64.DetourRing.choose_arcs
#check Erdos64.DetourRing.descend
#print axioms Erdos64.DetourRing.descend
#check Erdos64.DetourRing.three
#print axioms Erdos64.DetourRing.three
#check Erdos64.DetourRing.raise_power
#print axioms Erdos64.DetourRing.raise_power
#check Erdos64.DetourRing.three_or_double
#print axioms Erdos64.DetourRing.three_or_double
#check Erdos64.DetourRing.force
#print axioms Erdos64.DetourRing.force

#print Erdos64.TurnExpansion
#print Erdos64.DetourExpansion
#print Erdos64.TriangleFibers
#print Erdos64.branchesAt
#print Erdos64.separatedBranches
#check Erdos64.TurnExpansion.exists_isCycle
#print axioms Erdos64.TurnExpansion.exists_isCycle
#check Erdos64.TurnExpansion.dyadic
#print axioms Erdos64.TurnExpansion.dyadic
#check Erdos64.DetourExpansion.exists_isCycle
#print axioms Erdos64.DetourExpansion.exists_isCycle
#check Erdos64.DetourExpansion.dyadic
#print axioms Erdos64.DetourExpansion.dyadic
#check Erdos64.small_fiber_deficit
#print axioms Erdos64.small_fiber_deficit
#check Erdos64.TriangleFibers.unique
#print axioms Erdos64.TriangleFibers.unique
#check Erdos64.triangle_transfer
#print axioms Erdos64.triangle_transfer
#check Erdos64.triangle_reduction
#print axioms Erdos64.triangle_reduction
#check Erdos64.terminal_opening
#print axioms Erdos64.terminal_opening
#check Erdos64.triangle_terminal_path
#print axioms Erdos64.triangle_terminal_path
#print Erdos64.degreeDeficit
#print Erdos64.terminalEdges
#print Erdos64.OneDeficitBound
#print Erdos64.matchingPairs
#print Erdos64.TerminalChoice.clearAt
#print Erdos64.AdmissibleMatching.restrict
#print Erdos64.AdmissibleMatching.inPool
#print Erdos64.AdmissibleMatching.touches
#print Erdos64.AdmissibleMatching.inherited
#print Erdos64.AdmissibleMatching.captures
#print Erdos64.AdmissibleMatching.jointCondition
#print Erdos64.ResidualSelection
#check Erdos64.AdmissibleMatching.retained_gap
#print axioms Erdos64.AdmissibleMatching.retained_gap
#check Erdos64.AdmissibleMatching.even_after_deletion
#print axioms Erdos64.AdmissibleMatching.even_after_deletion
#check Erdos64.joint_witness
#print axioms Erdos64.joint_witness
#check Erdos64.AdmissibleMatching.quotient_deficit
#print axioms Erdos64.AdmissibleMatching.quotient_deficit
#check Erdos64.AdmissibleMatching.quotient_deficit_of_unique
#print axioms Erdos64.AdmissibleMatching.quotient_deficit_of_unique
#check Erdos64.AdmissibleMatching.terminal_gap
#print axioms Erdos64.AdmissibleMatching.terminal_gap
#check Erdos64.AdmissibleMatching.terminal_cycle_gap
#print axioms Erdos64.AdmissibleMatching.terminal_cycle_gap
#check Erdos64.AdmissibleMatching.terminal_even_cycle_gap
#print axioms Erdos64.AdmissibleMatching.terminal_even_cycle_gap
#check Erdos64.TerminalChoice.preselection_iff
#print axioms Erdos64.TerminalChoice.preselection_iff
#check Erdos64.TerminalChoice.cubic_eligible
#print axioms Erdos64.TerminalChoice.cubic_eligible
#check Erdos64.TerminalChoice.two_terminal_eligible
#print axioms Erdos64.TerminalChoice.two_terminal_eligible
#check Erdos64.AdmissibleMatching.capture_cube
#print axioms Erdos64.AdmissibleMatching.capture_cube
#check Erdos64.AdmissibleMatching.maximal_inherited
#print axioms Erdos64.AdmissibleMatching.maximal_inherited
#check Erdos64.AdmissibleMatching.survivor_avoids
#print axioms Erdos64.AdmissibleMatching.survivor_avoids
#check Erdos64.AdmissibleMatching.ordinary_capture
#print axioms Erdos64.AdmissibleMatching.ordinary_capture
#check Erdos64.AdmissibleMatching.escape_of_not_joint
#print axioms Erdos64.AdmissibleMatching.escape_of_not_joint
#check Erdos64.AdmissibleMatching.terminal_capture
#print axioms Erdos64.AdmissibleMatching.terminal_capture
#check Erdos64.residual_selection
#print axioms Erdos64.residual_selection
#check Erdos64.cubic_residual
#print axioms Erdos64.cubic_residual
#check Erdos64.two_terminal_residual
#print axioms Erdos64.two_terminal_residual
#print axioms Erdos64.path_invariants
#print axioms Erdos64.commonNeighbor_unique_of_no_dyadic
#print axioms Erdos64.AdmissibleMatching.quotient_cycle
#print axioms Erdos64.PairRing.count
#print axioms Erdos64.PairRing.noChord
#print axioms Erdos64.selectedSteps_even
#print axioms Erdos64.selectedSteps_all
#print axioms Erdos64.AdmissibleMatching.gap
#print axioms Erdos64.AdmissibleMatching.cycle_gap
#print axioms Erdos64.AdmissibleMatching.even_gap
#print axioms Erdos64.no_escapingMatching
#print axioms Erdos64.AdmissibleMatching.exists_of_cycle
#print axioms Erdos64.cubic_even_witness
#print axioms Erdos64.CounterexampleOrderMinimal.clean_cycle_through_add_two
#print axioms Erdos64.CounterexampleOrderMinimal.dyadic_path
#print axioms Erdos64.CounterexampleOrderMinimal.dyadic_path_between_neighbors
#print axioms Erdos64.affine_cover_card
#print axioms Erdos64.layer_bound
#print axioms Erdos64.layer_escape
#print axioms Erdos64.layer_representatives
#print axioms Erdos64.CutFamily.union_matching
#print axioms Erdos64.CutFamily.escape
#print axioms Erdos64.CutFamily.representatives
#print axioms Erdos64.contraction_invariants

open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let owned : Array Name := #[`Certificates, `CycleTransfer, `GraphCover,
    `FiniteModel, `K4Cover, `ThetaCover, `K4Lift, `ThetaLift, `ThetaParallel,
    `Rule30RelationalCore, `Rule30Bridge, `GraphCoverExamples, `Main, `Minimality,
    `Erdos64.Translation, `Erdos64.AbelianGauge, `Erdos64.AbelianCover,
    `Erdos64.AbelianSubdivision,
    `Erdos64.Reflection,
    `Erdos64.ReflectionCycles,
    `Erdos64.StarEmbedding,
    `Erdos64.AffineCover,
    `Erdos64.AffineSubdivision,
    `Erdos64.SolvablePrime,
    `Erdos64.PrimeCover,
    `Erdos64.GroupReflection,
    `Erdos64.SignedCover,
    `Erdos64.DerangementCover,
    `Erdos64.InvolutionCover,
    `Erdos64.CommonInvolution,
    `Erdos64.EvenAction,
    `Erdos64.EvenCover,
    `Erdos64.EvenOrbit,
    `Erdos64.CentralSquare,
    `Erdos64.DyadicLift,
    `Erdos64.CycleCut,
    `Erdos64.PairRing,
    `Erdos64.MatchingQuotient,
    `Erdos64.MatchingLift,
    `Erdos64.MatchingObstruction,
    `Erdos64.MatchingBoundary,
    `Erdos64.StarContraction,
    `Erdos64.PairIdentification,
    `Erdos64.CutPacking,
    `Erdos64.LayerSelection,
    `Erdos64.SimultaneousCuts,
    `Erdos64.Contraction,
    `Erdos64.PathIntersection,
    `Erdos64.PathFan,
    `Erdos64.PathTurns,
    `Erdos64.TwoCut,
    `Erdos64.ShoreSpectrum,
    `Erdos64.RunBound,
    `Erdos64.BoundaryPath,
    `Erdos64.TerminalEdge,
    `Erdos64.PathInvariants,
    `Erdos64.Separator,
    `Erdos64.SeparatorPair,
    `Erdos64.JointWitness,
    `Erdos64.TerminalDeficit,
    `Erdos64.TerminalChoice,
    `Erdos64.TerminalCut,
    `Erdos64.ResidualCapture,
    `Erdos64.TerminalCapture,
    `Erdos64.ResidualInvariants,
    `Erdos64.EvenDeletion,
    `Erdos64.TurnExpansion,
    `Erdos64.DetourExpansion,
    `Erdos64.TriangleDegree,
    `Erdos64.TerminalOpening,
    `Erdos64.TriangleReduction,
    `Erdos64.VariableRing,
    `Erdos64.PentagonArcs,
    `Erdos64.PentagonSum,
    `Erdos64.PentagonExpansion,
    `Erdos64.PentagonFactor,
    `Erdos64.PentagonTrace,
    `Erdos64.PeriodicCount,
    `Erdos64.PeriodicSum,
    `Erdos64.ThirdSum,
    `Erdos64.TraceSuffix,
    `Erdos64.BundleSquare,
    `Erdos64.NoTwo,
    `Erdos64.NearExit,
    `Erdos64.FarExit,
    `Erdos64.PentagonCover,
    `Erdos64.RouteRing,
    `Erdos64.RouteArithmetic,
    `Erdos64.RouteChoice,
    `Erdos64.ParitySelection,
    `Erdos64.ParityTrim,
    `Erdos64.ParityDegree,
    `Erdos64.ParityLift,
    `Erdos64.ParityReduction,
    `Erdos64.DyadicSubset,
    `Erdos64.HalfResidue,
    `Erdos64.DetourRing,
    `Erdos64.OddDescent,
    `Erdos64.SignedDetours,
    `Erdos64.ContactStar,
    `Erdos64.ContactSplit,
    `Erdos64.ContactTriangle,
    `Erdos64.TurnSums,
    `Erdos64.ExteriorBarrier,
    `Erdos64.TurnFan,
    `Erdos64.JointExit,
    `Erdos64.DecagonSwitch,
    `Erdos64.FaceSelection,
    `Erdos64.OddJoins,
    `Erdos64.JoinResidues,
    `Erdos64.MarkSelection,
    `Erdos64.DoubleReturn,
    `Erdos64.TerminalIdentity,
    `Erdos64.TerminalSeries,
    `Erdos64.DyadicSpacing,
    `Erdos64.TerminalSumset,
    `Erdos64.IntervalChain,
    `Erdos64.BridgeReturns,
    `Erdos64.TwoBridges, `Erdos64.ContactTree, `Erdos64.MixedIntervals, `Erdos64.CollapseContacts, `Erdos64.Placement, `Erdos64.BoundaryLift,
    `Erdos64.CapPlacement,
    `Erdos64.BlockCosts,
    `Erdos64.PassageScale,
    `Erdos64.CircuitCosts,
    `Erdos64.ExteriorTest,
    `Erdos64.ShiftedCycles,
    `Erdos64.MinorLengths,
    `Erdos64.TerminalPacking,
    `Erdos64.LinkPacking,
    `Erdos64.RimPacking]
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  for modName in owned do
    unless env.header.moduleNames.contains modName do
      throwError "Audit module was not imported: {modName}"
  let mut decls : Array (Name × Name) := #[]
  for (name, _) in env.constants do
    if let some idx := env.getModuleIdxFor? name then
      let modName := env.header.moduleNames[idx.toNat]!
      if owned.contains modName then
        decls := decls.push (modName, name)
  decls := decls.qsort fun a b => Name.quickLt a.2 b.2
  for (modName, name) in decls do
    let axs ← Lean.collectAxioms name
    if axs.any (fun ax => !(allowed.contains ax)) then
      throwError "Disallowed axioms in {name}: {axs}"
    let axText := String.intercalate "," (axs.toList.map Name.toString)
    logInfo m!"AUDIT_DECL|{modName}|{name}|{axText}"
  logInfo m!"AUDIT_DECLARATIONS|{decls.size}"
