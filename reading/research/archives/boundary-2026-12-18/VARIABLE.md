> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/VARIABLE.md) · source SHA-256 `3374d09a275cf38c7cf8f6e78c1616fea3fa6b7802418ef60b2a0871e5b18078`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Local variation reduction without common phases

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This calculation concerns the leading diagonal inequalities in [CYCLIC.md](CYCLIC.md). There is no stationarity, regularity or common-phase hypothesis in the calculation.

Take a finite triangular patch with $`0\le j\le m`$, $`0\le i\le L-j`$, or cyclic indices. Write $`A=h+u`$ and $`B=h-u`$, and suppose
```math
 A_{j,i}\ge A_{j-1,i},\qquad B_{j,i}\ge B_{j-1,i+1},\qquad A_{0,i}=B_{0,i}=0.
```
Fix $`b>0`$, and put $`[v]_b=\max(0,\min(v,b))`$. Keep rows 0 and $`m`$ fixed. For $`1\le j<m`$ define
```math
 f^+_{j,i}=u_{j,i}+[u_{j-1,i}-u_{j,i}]_b,\qquad
 f^-_{j,i}=u_{j,i}-[u_{j,i}-u_{j-1,i+1}]_b.
```
For each profile take the least heights determined by its parents recursively through row $`m-1`$. Thus $`A'=h'+f,\ B'=h'-f`$ obey
```math
 A'_{j,i}=\max(A'_{j-1,i},B'_{j-1,i+1}+2f_{j,i}),\qquad
 B'_{j,i}=\max(A'_{j-1,i}-2f_{j,i},B'_{j-1,i+1}).
```

**Lemma.** Both replacements give $`A'\le A,\ B'\le B`$ pointwise. In particular they fit the top, and so does any constant convex mixture, including mixtures with the original pair. For the plus profile,
```math
 B'_{j,i+1}\le\max(B_{j,i},B_{j,i+1}-2b)\qquad (j<m).
```
There is a reflected assertion for $`A'`$ in the minus profile.

**Proof.** Use the plus profile. The extra bound is true at the wall. Inducting from row $`j-1`$, $`B'\le B`$ follows from $`f\ge u`$. To see the extra bound, the term $`B'_{j-1,i+2}`$ is at most $`\max(B_{j-1,i+1},B_{j-1,i+2}-2b)`$ by induction. The other term is at most
```math
 \max(B_{j-1,i+1}, A_{j-1,i+1}-2u_{j,i+1}-2b)
```
since $`f_{j,i+1}\ge\min(u_{j-1,i+1},u_{j,i+1}+b)`$. Both maxima are bounded by the required expression. It remains to bound $`A'`$. At a site where $`f=u`$ this is immediate. Otherwise $`f_{j,i}\le u_{j-1,i}`$ and $`f_{j,i}\le u_{j,i}+b`$. By the extra bound in row $`j-1`$,
```math
 B'_{j-1,i+1}+2f_{j,i}\le
 \max(A_{j-1,i},B_{j-1,i+1}+2u_{j,i})\le A_{j,i}.
```
This proves the induction. Reflect $`i\mapsto L-j-i`$, $`u\mapsto-u`$ for the minus case.

For each profile an individual horizontal increment is between the corresponding increments of the old row and of the indicated parent row. The function of these two inputs is nondecreasing in both, and commutes with common translations. Mixing with a coefficient that changes by $`\epsilon`$ per step costs at most $`2b\epsilon`$ in this bound. The same comparison for the diagonal inequalities of the mixed pairs has error bounded by $`\epsilon`$ times the range of the two outputs on the parent row. In a finite-depth packing with bounded scaled heights, errors $`O_m(q)`$ in the input diagonal inequalities may be removed at the start by raising row $`j`$ by $`C_mjq`$, then restored at the end as errors of the same order.

For input constant in space in each row, the plus profile at a strict minimum with descending and ascending steps of magnitudes at least $`2b`$ saves at least $`2b`$ over that pair in the total variation. In fact the increments of $`f^+`$ are obtained by transferring up to $`b`$ of each negative step into the next step, with no transfer out of the final step. Mixing with the original profile with equal weights gives the average saving as a lower bound. The minus case transfers positive steps. This controls the least admissible heights, leaving the horizontal step inequalities to be paid separately.
