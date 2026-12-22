> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/ROW.md) · source SHA-256 `dc02677f29d9ef0893b6b509b102a1945ac0d527a0a562803fae272b1a72810c`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A finite replacement in a curved triangular array

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

The result excludes full layers with the scale of normal and tangential errors specified below. It does not yet exclude arbitrary interior packings. The construction addresses a difficulty raised by https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/supported-model.md and the more structured exclusions in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/ring-research.md. It does not prescribe any alternation, contacts or gaps along the rows.

## Statement

Use the notation and the polygon setting in [PROOF.md](PROOF.md). In particular the sides $`p_i p_{i+1}`$ have length 1, $`e_i=p_{i+1}-p_i`$, $`n_i=Je_i`$, $`a=\sqrt3/2`$, $`D`$ is the diameter, $`K`$ the convex hull, $`Y`$ the interior set and all distances with an endpoint in $`Y`$ are strictly greater than 1. Consider a putative sequence of global minimizers of this type with $`D\to\infty`$. Write $`q=D^{-1/2}`$. Centre indices at any chosen vertex, which can vary along the sequence.

**Theorem.** It is impossible to have both of the following properties.

1. On each fixed finite range of indices $`c q^2\le\delta_i\le C q^2`$ for the exterior turns, for fixed positive constants $`c,C`$.
2. For every fixed $`j\ge1`$ the interior contains points of row $`j`$ in the form
```math
 x_{j,i}=p_i+(j/2+q^2 u_{j,i})e_i+(j a+q h_{j,i})n_i,\qquad
 |u_{j,i}|+|h_{j,i}|\le B_j,
 \tag{1}
```
where $`B_j`$ are arbitrary fixed finite numbers. The array is required on every fixed finite patch for all sufficiently large members of the sequence. All listed points are distinct.

Only a finite patch is needed. Equivalently, given the bounds, there is a finite depth, width and diameter threshold beyond which such a patch is excluded. Otherwise take a sequence of larger and larger patches. This formulation provides no effective size for that patch. Tangential accuracy of order $`1/D`$ is stronger than closeness to a triangular lattice. A common change of indexing within a row is allowed when seeking the representation (1).

## The limiting height constraints

For every fixed patch the frames converge relative to one another. The limiting neighbours of $`x_{j,i}`$ in row $`j-1`$ have indices $`i,i+1`$, where $`x_{0,i}=p_i`$. By a diagonal limit, take limits of $`\delta_i/q^2`$, $`u_{j,i}`$, $`h_{j,i}`$ simultaneously on the half-lattice $`j\ge0`$, $`i\in\mathbb Z`$. Denote the limits by $`b_i,u_{j,i},h_{j,i}`$ and use zero heights and offsets at row 0. In the rest of the proof unadorned variables stand for these limits where there is no possibility of confusion.

The squared length of a diagonal from a parent to its child, less 1, is $`2a q`$ times the height difference, up to $`O(q^2)`$, using the actual variables before passage to the limit. In particular
```math
 h_{j,i}\ge\max(h_{j-1,i},h_{j-1,i+1}).
 \tag{2}
```
Along a row the two components of $`x_{j,i+1}-x_{j,i}`$ in the frame at $`i`$ are
```math
 1+q^2(u_{j,i+1}-u_{j,i})-ja\delta_{i+1}+O(q^3),\qquad
 q(h_{j,i+1}-h_{j,i})+O(q^2).
```
After squaring and taking the limit,
```math
 u_{j,i+1}-u_{j,i}
 +\tfrac12(h_{j,i+1}-h_{j,i})^2\ge ja b_{i+1}.
 \tag{3}
```
Consequently in every interval of $`L`$ consecutive steps in row $`j`$,
```math
 \sum\tfrac12(h_{j,i+1}-h_{j,i})^2\ge jac L-2 B_j.
 \tag{4}
```
Call the sum on the left the energy of the interval. It measures horizontal space available from differences in depth. We will increase it in each changed row. The positive surplus can then be distributed over the horizontal constraints by changing offsets.

## Finding a finite set of rows

For any $`A>0`$ there is a row all of whose heights are at least $`A`$. To see this, choose $`j`$ with $`jac>A^2/2`$. By (4) every interval of a sufficiently large fixed length in this row contains a height greater than $`A`$. Equation (2) propagates these heights one position farther to the left in each subsequent row, giving the claim. In particular from some level $`j_0`$ on all heights are at least 1.

Choose $`M`$ greater than 1 and than the upper bounds of rows $`1,\ldots,j_0`$. Restrict attention to rows through some fixed $`J>j_0`$ on which the last row has all heights at least $`M`$. We can take a further translation limit in $`i`$ in which every finite pattern recurs to any prescribed accuracy with bounded gaps. Here is a compactness argument. On rows 0 through $`J`$ take the closure of the set of translates, including the offsets and turns, in the product topology. This is a compact space on which the shift is a homeomorphism. Take a minimal nonempty closed shift-invariant subset by the nested compact set property and Zorn's lemma. The orbit of every member is dense in that subset. Translates of any relative neighbourhood cover the subset and finitely many suffice, so visits recur with bounded gaps. Fix a member. Equations (2)–(4) and the uniform height bounds persist. Any finite pattern in this member is approximated by translates of the first limit, hence by patches of the original packings.

Let $`m+1`$ be the first row in this member with all heights at least $`M`$. Each row $`1\le j\le m`$ contains a height strictly between 0 and $`M`$. For $`j\le j_0`$ use (4) and $`B_j<M`$, and otherwise use the lower bound 1 and the definition of $`m`$. By (4) each row is nonconstant. Hence in each of these rows there is a pair of neighbours with different heights, one of them strictly between 0 and $`M`$. For example start at such a height and walk to the first different value.

Take a nonnegative Lipschitz function $`f`$ with Lipschitz constant at most $`1/2`$, zero off $`(0,M)`$, which distinguishes the two heights in each of these finitely many pairs. One may assign distinct small positive values to the distinct interior heights in the pairs and interpolate linearly between them and the two zero endpoints. By recurrence, for some $`\gamma>0`$ in every sufficiently long interval of length $`L`$ and every row through $`m`$ starting at 1,
```math
 \sum \tfrac12(f(h_{j,i+1})-f(h_{j,i}))^2\ge\gamma L .
 \tag{5}
```
Both signs in $`h\mapsto h\pm f(h)`$ give increasing maps and fix 0 and every height at least $`M`$.

## A change that improves every row

Take $`L<R`$ with $`h_{m,L},h_{m,R}\le M-\delta`$ for some fixed $`\delta>0`$ and $`R-L`$ arbitrarily large. Such choices follow from recurrence. Change row $`j`$, $`1\le j\le m`$, precisely on
```math
 I_j=[L+m-j,R]\cap\mathbb Z .
```
In particular every child of a changed site is changed too, except in the fixed row $`m+1`$. Count both edges crossing the ends of $`I_j`$ in the energy of that row. All inequalities below are on one finite patch.

We first keep (2) weak. Give the sites of $`I_1`$ signs from $`\{-1,0,1\}`$ constant on blocks, with zero on end buffers of width at least $`2m`$ and outside this interval. For each site of higher rows through $`m`$ assign the maximum of the signs of its two parents. Outside $`I_j`$ the sign stays zero. With $`v`$ the assigned sign change the height $`h`$ to
```math
 H=h+v f(h).
```
The order (2) is preserved since the sign can only increase from parent to child, $`f\ge0`$, and the three maps are increasing. For the fixed row $`m+1`$ this holds too, since it has heights at least $`M`$ and all three maps fix those heights. At the unchanged row 0 the height is zero.

On a block of $`B`$ consecutive sites of row 1 give every site the same fair random sign $`\pm1`$, independently for different blocks. Partition the interval outside the buffers into such blocks and leave a remainder shorter than $`B`$ at sign zero. On the first $`B-m`$ steps of each block in every changed row the two sites have that common sign. For heights $`s,t`$ there the expected new half squared difference is
```math
 \tfrac12(s-t)^2+\tfrac12(f(s)-f(t))^2 .
```
Thus the expected gain on these steps of a block is at least $`\gamma(B-m)`$ when $`B`$ is large. The remaining $`m`$ steps associated to that block can cost at most a constant times $`m`$ by boundedness. The buffers, the remainder and the two ends can cost $`O_m(B+m)`$ in total with constants depending also on the fixed height bounds. Choose $`B`$ so large that the loss per block is less than a quarter of $`\gamma(B-m)`$. For each row the gain on the first $`B-m`$ steps in the different blocks is a sum of independent bounded variables with variance $`O_m(N B^2)`$ for $`N`$ blocks. By Chebyshev's inequality and a union bound over the fixed $`m`$ rows there is a choice for large $`N`$ giving at least half the expected gain on these steps in every row. This dominates the losses. Fix this finite patch and the choice, so the energy of every changed row strictly increases, including the two crossing steps.

Now make every inequality (2) involving a changed point strict. Every fixed parent of a changed site lies on the ancestry of either $`(m,L)`$ or $`(m,R)`$, or belongs to row 0. Indeed the only possible parents outside $`I_{j-1}`$ for $`j>1`$ have indices $`L+m-j`$ and $`R+1`$. Their original heights are at most $`M-\delta`$ by (2). Choose numbers
```math
 \max(0,M-\delta)<s_1<s_2<\cdots<s_m<M .
```
The assignment of constant $`s_j`$ on $`I_j`$ gives strict inequalities on all affected diagonals, including those to row $`m+1`$. Interpolate the changed heights $`H`$ slightly toward this assignment, leaving all unmodified sites fixed. By convexity of the order constraints and continuity of the finitely many energies we obtain strict diagonal inequalities together with strict gains. Denote these final heights by $`H_{j,i}`$.

## Realizing the gain with strict distances

In row $`j`$ let $`l`$ and $`r`$ be the sites just outside $`I_j`$, on the left and right respectively, and retain their limiting offsets $`u_{j,l},u_{j,r}`$. The quantity
```math
 G_j=u_{j,r}-u_{j,l}+
 \sum_{i=l}^{r-1}\left(\tfrac12(H_{j,i+1}-H_{j,i})^2-ja b_{i+1}\right)
```
is strictly positive by the gain and (3). Starting at the fixed left offset, define the new offsets $`U`$ by
```math
 U_{j,i+1}-U_{j,i}=ja b_{i+1}-\tfrac12(H_{j,i+1}-H_{j,i})^2+G_j/(r-l).
```
This ends exactly at the fixed right offset. The offsets are finite constants for this patch. There is no requirement to stay within the original bounds $`B_j`$.

Approximate the chosen patch in the original sequence, keeping an extra fixed margin of indices for all neighbours. More explicitly, for each positive integer $`s`$ first choose a translate of the original limit within $`1/s`$ on this fixed patch, then choose a member of the original sequence with $`D>s`$ approximating that translate to within $`1/s`$ there. The relevant frames are those at the translated indices. Replace only the indicated points by (1) with $`U,H`$ as coefficients. The expansions giving (2) and (3) show every changed diagonal has squared excess at least a fixed positive multiple of $`q`$, and every changed horizontal edge at least a fixed positive multiple of $`q^2`$. The constants may depend on the fixed patch. All the new points remain inside $`K`$, since the old interior points have depth at least $`a`$ and the changes are $`O(q)`$.

No unlisted neighbour can interfere. Around each changed point its six listed neighbours converge in the local frame to the six vertices of a regular unit hexagon centred at that point. Any different site which could conflict after the change would have to converge to a point of the unit circle there by original separation. Such a point is at distance at most $`2\sin(\pi/12)<1`$ from a vertex of the hexagon. This contradicts separation from that listed neighbour in the original packing. This also handles any extra points in $`Y`$.

Choose a vertex $`p_i`$ with both incident row-1 sites changed, away from the ends. Its distances to these sites have squared excess bounded below by a positive multiple of $`q`$, larger in order than the $`O(q^2)`$ movement to $`p_i^*`$. A different interior site approaching distance 1 from $`p_i`$ would have to lie in the limiting segment of the unit circle at height at least $`a`$. The two row-1 sites converge to its endpoints and every point of this segment is less than 1 from at least one endpoint. This is again impossible by separation. Thus all the new interior distances are strict and this vertex has no reflection blocker. The reflection and path argument in [PROOF.md](PROOF.md) decreases the diameter with the original point count. This contradiction proves the theorem.

## Numerical diagnostic

The local test [row_check.py](../../../../research/archives/boundary-2026-12-18/row_check.py) uses Python's decimal arithmetic. It sets $`q`$ to the square root of the constant turn instead, a fixed change in normalization for regular polygons. The first two rows alternate between heights $`0,p`$ and $`p,p+r`$ in scaled units with $`p^2=2a`$ and $`r^2=4a`$. The next row starts at $`p+r`$. Small positive perturbations keep the input strict. On two blocks of length 100 it alters the value at $`p`$ by opposite amounts $`1/2`$ and blends slightly toward constant row heights. Testing all affected steps, including the ends, gives energy gains $`24.569165`$ and $`24.185200`$ to six decimal places. For $`q=10^{-6},10^{-8},10^{-10}`$ the minimum changed horizontal squared excess divided by $`q^2`$ is about $`0.21788`$. Diagonal excesses remain positive and the tested reflection switches from blocked to clear. These calculations check a local example of the argument.

## Removing the bound on normal errors

In fact the hypothesis $`|h_{j,i}|\le B_j`$ can be replaced by $`q h_{j,i}=o(1)`$ on each fixed patch. Keep the tangential hypothesis for now. In the diagonal limit use the compact interval $`[0,\infty]`$ for the limiting heights. To justify this, the horizontal diagonal component has magnitude $`1/2+O(q^2)`$, and the vertical component toward the interior is $`a+q(h_{\rm child}-h_{\rm parent})+O(q^2)`$, which is positive. Hence the height of the child is at least the height of its parent minus $`O(q)`$ in scaled units. The possible negative parts thus tend to zero, and (2) holds even with infinite values. Equation (3) is required only between two finite heights.

Now take a minimal closed shift-invariant subset on **all** rows, using the countable product of compact spaces. If every height throughout that subset is finite, then the continuous coordinate at each fixed row is bounded over the compact subset. Shift invariance makes this a uniform row bound and the proof above applies.

Otherwise fix a member with an infinite height. In that row a height greater than 1 recurs with bounded gaps. Thus by (2) from some level $`j_0`$ on all heights are at least 1. The same argument works for every fixed finite threshold, using recurrence of an open condition. We never require recurrence of an infinite value itself. Row 1 has a zero in every two consecutive positions. Indeed the wall reflection must be blocked by one of the corresponding two row sites as in the main argument. Two strictly positive limiting heights, including infinity, would both clear it since $`q\gg q^2`$. This condition persists in translation limits.

Choose $`M>1`$ larger than the bounds of all **bounded** rows through $`j_0`$ of this member. Take $`m+1`$ the first row with all heights at least $`M`$, so $`m\ge1`$. In each row through $`m`$ there are heights below $`M`$ with bounded gaps. The bounded rows through $`m`$ give distinguished pairs for (5) exactly as before. Use just those pairs in choosing $`f`$, or set $`f=0`$ if there are none.

Cap all heights at a common finite $`T>M`$. This preserves (2). Choose $`T`$ larger than the suprema of the finitely many bounded rows through $`m`$. For each unbounded row $`j\le m`$ let $`N_j`$ bound the distance between successive indices with height below $`M`$. Increase $`T`$ until
```math
 (T-M)^2/(2N_j)>ja C N_j+2B_j+1
```
for every such $`j`$. Between successive indices of height below $`M`$ there are two possibilities.

* No height exceeds $`T`$. Then the original variables are finite there and summing (3) covers the required horizontal cost.
* Some height exceeds $`T`$. Even after the sign changes the capped heights include $`T`$ and a value at most $`M`$ on that interval. The energy is at least $`(T-M)^2/(2N_j)`$ by Cauchy–Schwarz. It exceeds the sum of $`ja b_{i+1}-(u_{j,i+1}-u_{j,i})`$ on those steps by more than 1.

For the first kind of interval, when the row is unbounded, take the sign argument into account as well. On steps internal to a constant-sign block the expected energy never decreases. On the second kind of interval the **unperturbed capped** energy already has surplus more than 1. Such intervals have positive lower frequency by recurrence of the open condition $`h>T`$ with bounded gaps. Thus before changes there is a strict surplus linear in length on each unbounded row, up to an end cost bounded by $`2ja C N_j+4B_j`$ for incomplete intervals. Choose the block length in the random sign argument sufficiently large to preserve a positive fraction of this surplus too. This works by the same bounded seam loss and variance bound, now with fixed cap $`T`$. Each bounded row still gains as in (5). We obtain $`G_j>0`$ on every row, which is all that is required.

Use the same strict interpolation and horizontal correction with the capped endpoints. On restoring an outside height larger than $`T`$, the horizontal squared difference at that end can only increase since every replacement height is at most $`T`$. If the outside height is infinite in scaled units, the actual vertical component of the step divided by $`q`$ tends to infinity in absolute value, whereas its horizontal component is $`1+O(q^2)`$. Hence this step is strictly safe as well. A fixed parent of a changed point is below $`M-\delta`$ or at most that value by the same ancestry argument. A fixed child above the top row can only help if it is higher than its cap. All actual displacements tend to zero, which still suffices for the six-neighbour argument. This proves the extension.

## A weaker tangential assumption

Write $`t_{j,i}`$ and $`d_{j,i}`$ for the actual tangential and normal errors, $`q^2u_{j,i}`$ and $`q h_{j,i}`$ in (1). In addition to allowing $`d_{j,i}=o(1)`$, the same contradiction follows under both (6) and (7) below. First suppose
```math
 t_{j,i}=o(q),\qquad
 t_{j,r}-t_{j,l}\le (ja c/2)(r-l)q^2+C_jq^2\qquad(l<r),
 \tag{6}
```
where each $`C_j`$ is fixed. The estimates are needed on each fixed finite patch. A common offset on an entire row may now be much larger than $`q^2`$. A uniform drift within the stated allowance is harmless.

Here are the modifications. Let $`w_{j,i}`$ be the limit of $`(t_{j,i+1}-t_{j,i})/q^2`$ in $`[-\infty,ja c/2+C_j]`$. Use these step variables in the shift space, replacing differences of $`u`$. Diagonal lengths still give (2) since the tangential error is $`o(q)`$. On a horizontal edge with two finite limiting heights, $`w`$ is finite by separation. Equation (3) holds with $`w`$ as the first term because $`(t_{j,i+1}-t_{j,i})^2=o(q^2)`$. The right side of (4) can now be taken as $`jac L/2-C_j`$. These bounds are closed under shifts and limits.

If some $`w=-\infty`$, a finite replacement giving a uniform improvement need not be able to correct that step by $`O(q^2)`$. The second hypothesis, which prevents this case, is
```math
 t_{j,i+1}-t_{j,i}\ge -C'_j q^2
 \tag{7}
```
on every such step. Under (7), all step variables are finite and bounded. In the cap argument use $`(ja C+C'_j)N_j+1`$ as the quantity to exceed. In the final correction, add $`q^2`$ times the cumulative sum of
```math
 ja b_{i+1}-w_{j,i}-\tfrac12(H_{j,i+1}-H_{j,i})^2+G_j/(r-l)
```
to the original tangential errors, with $`G_j`$ using $`\sum w_{j,i}`$ in place of the offset difference. This cumulative correction vanishes at both ends. The proof for finite and infinite outside heights still applies. Condition (7) is automatic in the original bounded-height setting by separation when $`t=o(q)`$.
