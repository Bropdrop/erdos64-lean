# Devine order-64 native replay

Michael Devine’s [published certificate and readers](https://github.com/MichaelDevine/mathematics/tree/1365fc57d24f5aab1fe262d785e8c93c63ffefce/erdos-gyarfas)
at `1365fc57d24f5aab1fe262d785e8c93c63ffefce` passed the native per-tree
checks across batches. **All 1,536 roots are accounted for.** This
supersedes the partial replay status in earlier checkpoints.

| Batch | Distinct roots | Decisions |
|---|---:|---:|
| Auxiliary, deficit at most two | 194 | 51,564,905 |
| Ordinary, initial selection | 405 | 25,758,415 |
| Ordinary, resumed | 937 | 18,942,969,865 |
| **Ordinary subtotal** | **1,342** | **18,968,728,280** |
| **Combined** | **1,536** | **19,020,293,185** |

Under the paper’s reductions and correctness of the native checks, the
scope is every nonempty finite simple graph of minimum degree at least
three through order 64, with cycle lengths 4, 8, 16, 32 or 64. The
auxiliary input covers deficit at most two through order 33. Its 17
short-rim trees have no order cap, so some largest visited orders exceed 33.
Lean’s `OrdinaryEG.ordinary_transfer_64` still requires `DefectBound G 33`
for all graphs in the vertex universe and `ClosesReduced V 64`.
`Replay.refute` requires child coverage, root coverage and accepted rows.
The native replay supplies no unconditional Lean proof. Neither order 65
nor the unrestricted conjecture follows.

## Check the receipts

Run from this directory with Python 3.8 or later. Only the first command
is needed for the packaged evidence. The other two are optional.

    python3 -I check_receipts.py
    python3 -I check_receipts.py --cert "$cert"
    python3 -I check_receipts.py --work /workspace/devine64

[receipts64.txt](receipts64.txt) contains six fields per line, in order
`stream c d s decisions max_order`. The first 599 lines preserve the
[initial selection](DEVINE.md), including the 15 separate auxiliary
rechecks after interleaved log output. The rest come from successful
[resume_devine.py](resume_devine.py) records in log pass order. There
were 941 starts and 937 unique passes. Ordinary zero-based indices
1042–1045 were started twice after an interruption. Each passed once.
The log ends with `All remaining ordinary readers passed`.

[check_receipts.py](check_receipts.py) derives both root sets from the
published rules. It rejects missing and duplicate roots, checks each
batch total and compares all six fields in root order with SHA-256 pins
computed from the original reports. It also pins the initial selection
and the complete pass order. With `--cert`, it reads the pinned
`base33.json` and `bound64.json` directly from an extracted certificate
directory. With `--work`, it additionally verifies the local initial
receipts, ordinary binary, log, and all 937 JSON records against the
full ordinary rows, reader hash, pass flags and start/end times. It
rebuilds the text in memory and compares it byte for byte. The raw
row-file digest covers concatenation in filename order.

A negative control transfers one decision between resumed roots while
preserving every batch total. It must exit 1 with
`bound64 per-root receipt mismatch`.

    sed '600s/233322/233323/;601s/329192/329191/' receipts64.txt |
        python3 -I check_receipts.py /dev/stdin

The receipt file SHA-256 is
`cd78a22306104ee9002b4418e4fd6ab2ff6733108445a93e401dd1eb466d232b`.
The log SHA-256 is
`c250c6204821aac8251a247071a5f070e622a3e16a3a146597600ebb2a3f02a2`.
See [DEVINE.md](DEVINE.md) for the archive hash, integrity checks, reader
controls and Lean version limitations.

## Reproduce the native search checks

The small receipt census checks consistency of the saved evidence. It
cannot authenticate execution, reconstruct any branch, or validate the
mathematical reductions. This run streamed ordinary data from the ZIP
and called the original `replay.replay` per tree, checking decoded bytes,
reader exit and receipt fields. It did not run the upstream command
end to end in one invocation. For a fresh verification, extract the
author’s full pinned archive, including both streams, and run there on
64-bit Linux with GCC and C++17 support.

    g++ -O3 -std=c++17 check_ordinary_base.cpp -o check_base
    g++ -O3 -std=c++17 check_ordinary_bound.cpp -o check_bound
    python3 replay.py 64 --jobs 4
