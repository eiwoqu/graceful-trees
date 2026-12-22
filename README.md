# A polynomial order bound in the number of leaves for alpha labelings

**Xuchen Zhang** · 22 December 2026

[Read the self-contained proof](PROOF.md) · [Finite checks](check.py) · [Licenses](LICENSE.md)

An $N$-vertex tree with $\ell\ge2$ leaves admits an $\alpha$-labeling, hence a graceful labeling, under the sufficient condition

$$
N-1\ge (2\ell-3)[2^{16}(2\ell-1)]^{50000}.
$$

Only one long path is required in the underlying subdivision theorem. Other path lengths may vary independently. The bound is extremely large. No optimality, priority or resolution of the general graceful tree conjecture is claimed.

Xuchen Zhang directed the project and coordinated the release. The manuscript presents a mathematical argument developed, checked and written primarily by AI systems. It has not been peer reviewed or formally verified. See the end of the proof for related work and the distinction between an explicit bound for alpha labelings and asymptotic ordinary gracefulness.

## Reproduce the finite checks

Run Python 3.9 or newer with the standard library and assertions enabled.

~~~sh
python3 -B check.py
~~~

Expected output

~~~text
Alternating paths checked: 4192
Simultaneous attachments checked: 1026
Excluded alpha orders on the three-arm example: 144
~~~

The checks construct small alternating paths, test the column imbalance identity, and verify the bridge sums and compressed internal sum intervals for selected simultaneous attachments. They also enumerate both column orders for every possible ranking of a three-arm tree with all arms of length two, showing that this small tree has no alpha labeling. This last check concerns the extra two-class requirement. The program does not implement the full construction or prove the theorem by enumeration.

The original manuscript and documentation are licensed under CC BY 4.0. Original code is licensed under MIT.
