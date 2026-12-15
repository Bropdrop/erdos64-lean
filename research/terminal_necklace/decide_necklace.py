"""Decide whether any fixed-edge necklace copy count avoids every dyadic length.

Input is an exact finite spectrum of positive integers. This does not assert
that a graph with the supplied spectrum or required degree conditions exists.
"""
import argparse
import json
from necklace import (boundary_certificate, bulk_certificate, convolution,
                      constructive_copy_count, period_data, powers_hit)


def decide(values):
    values = sorted(set(values))
    if not values or any(type(v) is not int or v < 1 for v in values):
        raise ValueError('Supply a nonempty finite set of positive integers')
    out = {'spectrum': values, 'join_type': 'one added edge per join',
           'minimum_copy_count': 3,
           'graph_existence_asserted': False}
    count, kind = constructive_copy_count(values)
    if count is not None:
        return dict(out, avoiding_copy_count_exists=True,
                    witness_copy_count=count, certificate=kind)
    h, _ = period_data(values)
    A, B, C, threshold = bulk_certificate(values)
    if threshold is None:
        cert = boundary_certificate(values)
        witnesses = cert['finite_failing_t_before_T0'][:]
        if cert['infinite_family_witness_t'] is not None:
            witnesses.append(cert['infinite_family_witness_t'])
        return dict(out, avoiding_copy_count_exists=bool(witnesses),
                    witness_copy_count=min(witnesses) if witnesses else None,
                    certificate='boundary_semigroup_and_power_residues',
                    normalization_scale=h, boundary=cert)
    bits = 1
    for n in range(1, threshold):
        bits = convolution(bits, A)
        if n >= 3 and not powers_hit(bits):
            return dict(out, avoiding_copy_count_exists=True,
                        witness_copy_count=n, certificate='exact_finite_sumset',
                        normalization_scale=h, bulk_B=B, bulk_C=C,
                        all_counts_at_least_threshold_hit=threshold)
    return dict(out, avoiding_copy_count_exists=False,
                witness_copy_count=None,
                certificate='finite_check_and_eventual_bulk_interval',
                normalization_scale=h, bulk_B=B, bulk_C=C,
                all_counts_at_least_threshold_hit=threshold)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spectrum', nargs='+', type=int)
    args = parser.parse_args()
    print(json.dumps(decide(args.spectrum), indent=2))
