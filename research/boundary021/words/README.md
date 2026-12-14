# Alternating visits at length 17

Use the [partial pairing enumeration and coverage proof](../../boundary020/four/WORDS.md).
Take a single 17-link straight circuit in the simple graph of
two-edge links with four occupied positions per pentagon. If
visits to two pentagons alternate then its pentagons and links
alone contain a simple dyadic cycle in the host.

The minimum circular gap $d$ between two occurrences of a block
is at least three by simplicity and at most eight by order.
Rotate a minimum gap to positions $0,d$. The [driver](check.py)
runs the same generator and simultaneous assignment tests as at
smaller orders, without changing the preceding evidence. The
counts include multiple representations when shortest gaps tie.

| Gap | Normalized words | With alternating visits |
|---|---:|---:|
| 3 | 989837 | 989097 |
| 4 | 341420 | 341276 |
| 5 | 94946 | 94909 |
| 6 | 18525 | 18515 |
| 7 | 1621 | 1618 |
| 8 | 129 | 128 |

All alternating cases admit a witness for every possible assignment.
Run `python3 research/boundary021/words/check.py` or append
`--gap 3` to reproduce one row. Each row is an independent
checkpoint. The check regenerates the cases and raises an error
on the first failed assignment. The
[nonalternating case](../surround/README.md) needs the rest of the
graph, since the isolated 17-link example has no dyadic cycle.
