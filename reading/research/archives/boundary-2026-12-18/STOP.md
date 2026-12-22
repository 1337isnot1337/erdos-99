> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/STOP.md) · source SHA-256 `3edc226960cb9ed26705083f636432c49d3ad1a93e356531b2baa25d3b657a02`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Stopping a shift on an arc with all jumps of the same sign

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Use [ARC.md](ARC.md), [CYCLIC.md](CYCLIC.md) and [SWITCH.md](SWITCH.md). This argument concerns an arc of length comparable to $`\sqrt D`$ in a hypothetical strict optimizer.

## 1. Result and conventions

**Theorem.** The hypotheses of §1 of the arc note are inconsistent. In particular, assume the strictly filled polygon setting with the disk limit, all turns tending uniformly to zero, $`q=D^{-1/2}`$, $`a=\sqrt3/2`$. On an interval of length at least $`T_0/q`$, $`T_0>0`$ fixed, suppose $`c q^2\le\delta_i\le C q^2`$ for fixed $`0<c\le C`$. Assume, on this arc only, distinct sites in every fixed number of rows,
```math
 x_{j,i}=p_i+(j/2+t_{j,i})e_i+(ja+q h_{j,i})J e_i,
 \quad e_i=p_{i+1}-p_i,
 \qquad U_{j,i}=t_{j,i}/(2a q)\to u_j
```
uniformly in $`i`$ in each fixed row, with $`|h_{j,i}|\le B_j`$ there. The wall has label zero with $`h=U=0`$. Suppose
$`\sum_{j\le m}|u_j-u_{j-1}|=O(m)`$.
Then there is a change producing a smaller diameter at the same count for all sufficiently large members, a contradiction. No bound as $`j`$ grows is needed on $`B_j`$. The assumptions are extra restrictions and are not established here for general optimizers.

By the arc note it remains to consider $`u_1=0`$ and $`u_j`$ monotone with successive jump magnitudes bounded away from zero eventually. We can use $`u_j`$ nondecreasing. Reflection of the whole picture and reversal of indexing preserves the hypotheses. Indeed in the reversed frame the site formerly indexed by $`i`$ is based at the former $`p_{i+j}`$ and uses the reversed edge there. This gives the opposite sideways coordinate and the same normal coordinate up to $`O_j(q^2)`$ in unscaled units by summing the turns on the fixed window. We have buffers for every fixed number of indices by shortening the given interval. Write
```math
 b=\min\{j:u_j>0\}\ge2,\qquad p^{\rm cost}_j=2(u_j-u_{j-1}).
```
Below write $`\pi_j=p^{\rm cost}_j`$ and use prices $`P_j=0`$ through $`b`$, $`P_j=\pi_j`$ thereafter. Column $`v=i+j`$ is used together with the original index $`i`$. Thus the two children of $`(j-1,v)`$ in column notation are $`(j,v)`$ and $`(j,v+1)`$. We explicitly specify when using $`i`$.

Use the actual signed coordinates
```math
 A_{j,v}=h_{j,i}+U_{j,i},\qquad B_{j,v}=h_{j,i}-U_{j,i}.
```
Here $`B_{j,v}`$ with two indices denotes this coordinate, not the height bound $`B_j`$. In a limit, $`B`$ is the residual $`z`$ of the arc note. All estimates at a fixed number of rows are uniform. With prime denoting a replacement, it is enough at leading order that $`B'`$ increase on the same-column diagonal and $`A'`$ increase on the other diagonal (same $`i`$), each with a fixed positive margin. The old inequalities hold with error $`O_j(q)`$, in particular $`B_{j,v}\ge-O_j(q)`$ and $`A_{j,v}\ge 2u_j-o(1)`$. The sharper lower bound $`A_{j,v}\ge-O_j(q)`$ follows along same-$`i`$ diagonals from the wall. In each row the old horizontal constraint gives
```math
 U_{j,i+1}-U_{j,i}\ge -C_j q . \tag{1}
```
These follow by expanding the squared lengths. More precisely, for either diagonal let $`d=(\pm1/2,a)`$ be the leading vector in the parent frame. The actual child minus parent is
```math
 d+q(2a\Delta U,\Delta h)+q^2 L+O_j(q^3), \tag{2}
```
where the contribution $`L`$ of the unperturbed positions is bounded in terms of $`C,j`$ only and is identical before and after the replacement. The last error may depend on the fixed bounds on both sets of coordinates, as all angular changes are $`O(q^2)`$. Thus an increase in the appropriate signed coordinate by $`K_j q`$ suffices for strictness, with $`K_j`$ chosen in terms of $`C,j`$ only, by **discarding** the nonnegative square. Another useful test compares to the actual old length. If both endpoints change by at most $`r`$ in $`(U,h)`$, the change in the half squared length divided by $`a q`$ is the change of the signed difference up to $`O_j(r q)+O_j(q^2)`$, for $`r\le1`$, with the old height bounds included in the constants.

The steps of the proof are as follows. First a consequence of the switch argument supplies a finite depth $`n`$ with a large supply of possible wall heights. On a first interval also build a small negative sideways shift in rows $`b,\ldots,n-1`$. On a second interval go to a much smaller positive wall shift, using a possibly much larger depth. The stored negative shift remains fixed. On the final interval let that shift increase towards zero, enough to cover the horizontal requirements on all those later rows. In the earlier rows the very last step is paid for by one tall wall site and its successors. Here the errors $`U_{j,i}-u_j`$ may be much larger than $`q`$, and will be used explicitly.

## 2. The large early targets

Fix $`0<d<\min(1,u_b)/4`$ and any finite $`F>1`$. For all sufficiently large fixed $`n>b`$ we can use the following block test, with uniform positive margin depending on $`d,F,n`$. In the limiting version the unchanged upper residual is $`z_n`$. Use nonnegative fields $`Z`$ in rows $`0\le j<n`$, satisfying
```math
 Z_{j,v}\ge Z_{j-1,v},\qquad Z_{j,v+1}\ge Z_{j-1,v}-P_j,\qquad
 Z_{n,v}=z_{n,v}+d/2. \tag{3}
```
The targets for $`\frac12|\Delta Z_j|^2`$ in horizontal mean are $`F`$ for $`0\le j<b`$ and $`j`$ times $`a`$ times the limiting mean normalized turn for $`b\le j<n`$. On finite intervals use $`(B_{n,v})_++d/2`$ at the top and the corresponding finite mean turns. One may take short blocks of length between $`L_D`$ and $`2L_D`$ with $`qL_D\to0`$, $`L_D\to\infty`$ and $`U_{j,i}-u_j=o(q L_D)`$ for the finitely many rows concerned. One can require zero in any fixed buffers on the variable rows, imposing (3) for the zero extension. The conclusion applies throughout the indicated arc, with fixed buffers to spare. It applies also with fixed changes to the endpoints of a block within each row.

Indeed if arbitrarily large $`n`$ fail, extract the separating laws of §4 of the arc note for these $`n`$. That extraction is a block test alone. It uses the fixed-depth recurrence, energy lower bounds and weak convergence, without requiring the existence of opposite shifts. The baseline is zero through $`b-1`$ and $`z_j+d/2`$ thereafter. Test (1) of that section holds with $`B=b`$. The proof in that section and the switch note then forces both signs of the **late** steps, impossible since they all have the same orientation. For clarity, in applying the bounds of the switch note the fixed allowance there can be taken as $`d/2`$ and the fixed loss as $`F`$. A positive early weight is forced by the single-row additions, and after normalization some row $`s<b`$ has weight at least $`1/b`$. It is harmless if $`s=0`$. The cap test starts there, with at most $`b`$ free initial turns. The delayed starts are after $`b`$ and the elementary cost and sign assumptions for the tail are $`P_j\ge p_*>0`$ eventually and $`\sum_{j\le m}P_j=O(m)`$. Nothing in the conclusion of the switch argument requires opposite signs as an input. The implementation of weak tests on finite blocks, including the strict margin in the means, is as in §2 of the cyclic note.

In particular, for such an $`n`$ define the cap
```math
 C_v=\min_{\text{paths }(0,v)\to(n,w)}
 \left((B_{n,w})_++\text{sum of the turning prices }P_j\right).
```
Every allowed first entry is bounded above by $`C_v+d/2`$. By the first target, on every subinterval of any fixed positive multiple of $`1/q`$ the mean of $`C_v^2`$ is at least $`F/2-1`$ for large members. In detail, tile with short blocks, losing only vanishing fractions at seams for this fixed $`n`$. For a nonnegative list, half the squared-difference mean is bounded by the mean square including endpoints (use zero extension). Use $`(C_v+d/2)^2\le2C_v^2+d^2/2`$. The caps are bounded uniformly for this fixed $`n`$.


## 3. Constants for the last interval

Use $`0<T<T_0/5`$ and $`d_0`$ as in §2. We give the last-interval constants first because the choice of the second depth will depend on them. For $`j<b`$ use
```math
 D_{j,v}=\max_{0\le l\le j}(-U_{l,v-l})_+ .
```
All are $`o(1)`$ uniformly, and $`D_{0,v}=0`$. From (1) they increase by at most $`C_* q`$ per column for a fixed $`C_*`$. We have
```math
 B_{b-1,v}\ge 2D_{b-1,v}-C_*q, \tag{4}
```
since $`B_{l,v}=A_{l,v}-2U_{l,v-l}`$, $`A_{l,v}\ge-O_b(q)`$, and the old same-column comparisons have error $`O_b(q)`$. Enlarge $`C_*`$ to cover the constants in (1) for these rows and twice the sufficient constants $`K_j`$ in (2) through row $`b`$. Also include twice the bound for the old signed B error on entry to row $`b`$, which depends only on the fixed data through that row.

Choose fixed negative numbers $`r_0<\cdots<r_{b-1}<-2C_*-10`$ with increments greater than $`2C_*+1`$. Choose $`K>|r_0|+10`$. Use a constant $`J_0`$ so large that
```math
 2a(J_0-K-2C_*)>ba C+10,\qquad J_0>1.
```
Choose $`H_0>10+4\max_{j<b} B_j`$ large enough that $`H_0^2/(16a)>2J_0`$. For an ending wall mark of height $`H\ge H_0`$ we use the credit
```math
 g(H)=H^2/(16a).
```
Use §2 with $`d_0`$ and choose $`F`$ sufficiently large in terms of these constants and $`b`$. Require also $`F>baC+10`$. Fix a depth $`n`$ for this test. The following version of the cap supply holds on any prospective terminal interval of fixed positive length in the variable $`q i`$.

* Take marks of height $`H_v=C_v/2`$ wherever this is at least $`H_0`$, retaining only a single residue class modulo $`b+2`$, chosen to maximize the sum of credits on that interval. Discard sites in any fixed number of initial buffer columns.
* The sum of retained credits is at least $`4J_0`$ times the number of columns. Indeed before the residue choice the mean credit is at least $`(F/2-1-4H_0^2)/(64a)-o(1)`$. This explains how large $`F`$ needs to be. The number of discarded columns may depend on the final depths and other fixed choices.
* For any retained mark propagated by (3), every request (height less the path cost) to the top has slack at least $`H_0`$ against $`(B_{n,w})_+`$. This holds also for the request from any intermediate descendant followed straight to the top.

Use $`e>0`$ small. In rows $`b,\ldots,n-1`$ it will measure a **decrease** in $`U`$. Take $`e<\min(1,u_b,d_0)/20`$. Impose also the following restrictions.

1. With $`\rho=1/n`$, make the comparison error $`O_j(r q)+O_j(q^2)`$ following (2) less than $`\rho q/2`$ for $`r\le 3e`$ and large members on the steps from row $`b+1`$ through the top $`n`$. Only the original array and downward shifts of size at most $`e`$ plus at most $`q`$ in the signed normal coordinate are used here.
2. The positive energy margin of the test with $`d_0,F,n`$ must exceed $`6ae/T`$. This is possible with $`n`$ already fixed.

Choose $`J_1>1`$ with $`2a(J_1-\max_{j<n} C_j)>naC+10`$, with $`C_j`$ the constants in (1). Now take $`0<d\ll\min(d_0,e)`$ small enough that
```math
 2d/J_0<T,\qquad 4J_1d/J_0< e/8,\qquad 4d<u_b/4 .
```
Here $`d`$ will be the remaining positive shift just before the last interval. Use §2 a **second** time with $`d`$, a target $`F'>baC+10+4ad_0/T`$, and some $`N>n`$ large enough. In particular none of the smallness requirements on $`e,d`$ involved $`N`$.

## 4. Building the shifts before the last interval

Use $`L=\lfloor T/q\rfloor`$, translating indices within the given arc. The first interval uses original indices $`0\le i<L`$ for rows $`0\le j<n`$. The second starts at $`i=L`$ for rows $`0\le j<N`$ and ends at **column** $`v=2L-1`$ in every such row. Write $`v_0=2L`$. The additional rows $`n,\ldots,N-1`$ are unchanged outside the second interval. We first describe the chosen phases $`f_j`$ on the two intervals.

* On the first interval let $`f_j=d_0`$ before $`b`$, and $`f_j=u_j+\beta`$ from $`b`$ through $`n-1`$, where $`\beta`$ decreases linearly from $`e/4`$ to $`-e`$.
* On the second interval let $`f_j=D`$ before $`b`$, with $`D`$ decreasing linearly from $`d_0`$ to $`d`$ over $`L`$ steps. Keep $`f_j=u_j-e`$ for $`b\le j<n`$. In the additional rows $`n\le j<N`$ let $`f_j=u_j+\beta'`$ with $`\beta'`$ decreasing linearly from $`\zeta`$ to $`-\zeta`$ over $`L`$ steps. Choose $`0<\zeta<\min(e/4,d/16)`$ small enough that $`5a\zeta/T`$ is below the margin for the second test. Here $`D`$ in a formula for these phases denotes a shift function, distinct from the packing diameter. All interpolations use the original index $`i`$ and may be evaluated within a bounded number of indices of their ends.

On both intervals write $`D=d_0`$ on the first and use the specified function on the second. Choose $`\ell_j=(j+1)d/(16N)`$ for $`j<N`$. With $`Z`$ from the respective tests use
```math
 h'_j=f_j-D+\ell_j+Z_j,\qquad U'_j=f_j+o(1), \tag{5}
```
where the tangential corrections are chosen by horizontal balancing. These wall heights are positive. Ignoring $`o(1)`$, the signed coordinates are
```math
 B'_j=-D+\ell_j+Z_j,\qquad
 A'_j=2 f_j-D+\ell_j+Z_j .
```
On A steps $`2(f_j-f_{j-1})\ge P_j`$ internally. This includes the transition at $`b`$ and in the second interval the transition at $`n`$. On B steps the shift $`D`$ differs between endpoints by $`O(q)`$ at most. Hence (3) and the increments of $`\ell`$ suffice. At a fixed top the $`D`$ term covers the allowed $`d_0/2`$ or $`d/2`$ and any upward shift of the final variable phase, including $`2\zeta`$. The top with old $`B`$ can use $`(B)_+`$ at a cost $`o(1)`$. In (5) the correction to $`U`$ does not enter the chosen height.

Here are the other seam checks for these two intervals. Keep $`Z=0`$ in fixed buffers next to all the ends, including the transition at $`L`$. At a left end of a new row a B step can go from a moved parent into a fixed child on its left. It has $`B'_{\rm parent}<0`$ with fixed margin and the old child has $`B\ge-o(1)`$. At the seam $`i=L`$, B steps between two changed sites have the same $`D`$ up to $`o(1)`$ and the row increment in $`\ell`$. A steps use the same $`i`$ at both ends, so starting the additional rows there causes no issue. At the final column of the second interval, the outgoing A of a parent in the additional rows is at most $`2u_j+2\zeta-d+d/16+o(1)`$, less by a fixed amount than the A of the next old child. The same bound or a stronger one holds from row $`n-1`$ to the old row $`n`$. No B comparison crosses a constant-column cut.

For the horizontal steps the half squared length excess divided by $`q^2`$ is
```math
 \frac{2a}q\Delta f_j+\Delta w+\tfrac12(\Delta h'_j)^2
        -ja\delta_{i+1}/q^2+o(1),\qquad U'=f+q w/(2a).
```
In (5) the height corrections to $`Z`$ are slowly varying, so contribute $`o(1)`$ to its energies. The phase costs are covered by the choices of $`F,F',e,\zeta`$. Use the short blocks of §2 with the construction in §2 of the cyclic note, balancing by the successive differences of $`w`$ with $`q w=o(1)`$. Include the step across $`i=L`$ in the preceding interval for rows that continue, taking endpoint corrections zero and the second interval initial height with zero residual. This single comparison costs only $`O(1)`$ in a block sum and has $`\Delta f=O(q)`$. On a row ending before a leading jump of the phase, use only internal steps in the last block, ending with zero correction. The initial steps into newly changed rows have phase gain bounded below by a fixed positive number from $`d_0,e/4`$ or $`\zeta`$. The steps from the additional rows back to unchanged sites gain at least $`\zeta/2`$. The joins to the terminal interval will likewise have positive leading gain. All these choices are for fixed constants before $`q\to0`$.


## 5. Ending the earlier rows

Use columns starting with $`v_0`$. In this section the row is $`j<b`$ and its original indices start at $`i=v_0-j`$. For the common bookkeeping let $`i_*=v_0-b+1`$ and $`D_*=5d/4`$. Choose the available marks in §3 on the next $`\lceil 2d/(J_0 q)\rceil`$ indices starting at $`i_*`$, with none through $`v_0+b`$. Let $`g_i`$ be their credits and zero elsewhere. End at the first index $`l`$ for which
```math
 \sum_{i_*\le i\le l}(g_i-J_0)\ \ge\ D_*/q.
```
The credit sum ensures such an index. It is marked. Use the marks through $`l`$ only. Set
```math
 w_i=K q+D_* - q\sum_{i_*\le t<i}(g_t-J_0),\qquad i_*\le i\le l .
```
Thus $`Kq<w_i\le 4d`$ eventually, $`\Delta w_i=q(J_0-g_i)`$, and $`w_l\le q(K+g_l-J_0)`$. This $`w_i`$ is in phase units, replacing the correction notation in §4. All $`g_i`$ are bounded for the fixed $`n`$.

A mark at wall column $`s`$ of height $`H_s`$ requests its height on columns $`s,\ldots,s+j`$ of row $`j<b`$. These intervals are disjoint with a gap. Let $`Z_{j,v}`$ equal the requested height or zero if absent. The row changes through **original index $`l`$**, so ends at column $`m_j=l+j`$. Use
```math
 U'_{j,i}=-D_{j,v}+w_i,\qquad
 h'_{j,i}=D_{j,v}+w_i+q r_j+Z_{j,v}.
 \tag{6}
```
Consequently
```math
 A'_{j,v}=2 w_i+q r_j+Z_{j,v},\qquad
 B'_{j,v}=2 D_{j,v}+q r_j+Z_{j,v}.
```
The early A steps keep $`i`$ and the early B steps keep $`v`$. The increments of $`r_j`$ suffice in (2), since requests cannot decrease on either step and $`D_{j,v}`$ cannot decrease with $`j`$ at fixed $`v`$. When an upper changed site at $`v=m_j`$ has its B parent unchanged to the right of row $`j-1`$, it has the large request $`H_l`$, dominating the entire old early bound. Every A child of a changed early parent through row $`b-2`$ is still changed. The wall heights are positive, at least $`(K+r_0)q`$ in scaled units.

On each internal horizontal step the phase increase is at least $`q(J_0-g_i-C_*)`$. Whenever $`i`$ is a mark, the two consecutive $`Z`$ values at original indices $`i,i+1`$ in **every** one of these rows are $`H_i,0`$, since row $`j`$ ends its request at column $`i+j`$. The height difference has absolute value at least $`H_i-o(1)`$ on these internal exits. On the final step to the unchanged site use
```math
 U_{j,l+1}\ge -D_{j,l+j}-C_*q,\qquad
 U_{j,l+1}-U'_{j,l}\ge q(J_0-K-g_l-C_*).
```
The final height difference has magnitude at least $`H_l/2`$ eventually by choice of $`H_0`$. In each row the horizontal test follows by keeping the linear tangential term and the normal square, with $`2a g_i=H_i^2/8`$, and the definition of $`J_0`$. In detail, in the old side frame the horizontal component is $`1+2a q\Delta U-ja\delta_{i+1}+O_j(q^3)`$ and the normal component $`q\Delta h+O_j(q^2)`$. The nonnegative square of the horizontal change can be discarded even when $`\Delta U`$ is larger than order $`q`$.

At the first site (6) has $`U'=5d/4+o(1)`$ compared with the preceding $`d+o(1)`$, giving the positive jump for the horizontal seam. On an A step entering (6) from column $`v_0-1`$ in §4 the old changed parent has A at most $`d+d/16+o(1)`$ while the new child has A at least $`5d/2-o(1)`$. Thus the left joins for these rows are strict.

## 6. Spending the stored shift

In the last interval, for $`b\le j<n`$ put
```math
 E_i=3e/4-J_1 q(i-v_0),\qquad
 U'_{j,i}=U_{j,i}-E_i .
```
The final column $`m_j`$ of each of these rows will be $`m_{j-1}`$ or $`m_{j-1}+1`$. Thus $`v_0-n\le i\le l`$ and $`e/2<E_i<e`$ eventually. The initial horizontal join has phase gain $`e/4+o(1)`$. All internal horizontal steps are adequate by (1) and the choice of $`J_1`$ regardless of the bounded new heights. The step to the unchanged site on the right gains at least $`e/2-o(1)`$ in phase.

Propagate all the chosen marks by maxima to row $`n`$, with straight price zero and turning prices $`P_j`$ of §1. Denote the result in row $`j`$ by
```math
 G_{j,v}=\max_{s,\ {\rm paths}\ (0,s)\to(j,v)}
           (H_s-\text{path cost}),
```
using $`-\infty`$ where there is no such path. Keep negative values in this formula. The maximum is over the chosen marks only. In the early rows this agrees with $`Z`$ wherever finite. For every finite value at any later row we have
```math
 G_{j,v}\le (B_{n,v})_+-H_0 \tag{7}
```
by taking the remaining steps straight. Choose fixed $`0<s_b<s_{b+1}<\cdots<s_{n-1}<e/16`$. The new heights are determined by
```math
 B'_{j,v}=\max\{B_{j,v}-(n-j)\rho q,\ G_{j,v}+s_j\},
 \qquad h'_{j,i}=U'_{j,i}+B'_{j,v}. \tag{8}
```
Call the terms the old-value and mark branches. Starting from $`m_{b-1}=l+b-1`$ take $`m_j=m_{j-1}+1`$ exactly when, at $`v=m_{j-1}+1`$,
```math
 G_{j,v}+s_j>B_{j,v}+e/8. \tag{9}
```
Otherwise take $`m_j=m_{j-1}`$. Change the sites of row $`j`$ for $`v_0\le v\le m_j`$.

We check every diagonal.

* From a parent on the old-value branch to a changed child, first use the old-value branch of the child. On A steps $`E_i`$ is identical at both ends, and on B steps the shift cancels from the comparison. The signed difference thus improves by $`\rho q`$, sufficient by (2) and the first restriction on $`e`$. The same argument holds on a B step to the fixed top using the original top as the old-value branch there. On an A step to the top or to an unchanged child on the right, the parent A decreased by $`2E_i+(n-j)\rho q`$, giving a fixed margin. Increasing a child's height by selecting the mark branch only improves these checks because the normal separation is $`a+o(1)`$.
* From a parent on the mark branch, on every internal step to a changed child through row $`n-1`$ use the mark branch of that child. In the B comparison this gains at least $`s_{j+1}-s_j`$. In the A comparison the phase gain $`2(u_{j+1}-u_j)`$ pays exactly the turning price $`P_{j+1}`$, up to $`o(1)`$, and the $`E_i`$ cancel. For a step to the top use (7) at the top after that step. In the A comparison the decrease of the parent's phase is also favourable.
* On passage from row $`b-1`$ to $`b`$, an unmarked B parent has $`B'_{b-1,v}\le B_{b-1,v}-(C_*+10)q`$ by (4). By the choice of $`C_*`$ in §3 the possible old B error at this step and the sufficient constant in (2) together cost at most $`C_* q`$. Thus even the old-value branch in (8) suffices. A marked B parent passes its request without loss in price and gains $`s_b-o(1)`$ using $`D_{b-1,v}=o(1)`$. On every A step into row $`b`$ the previous phase term $`2w_i\le8d`$ is more than covered by $`2u_b-2E_i`$ if $`d`$ is as in §3. A request passes at zero price on that step. Without one, $`B_{b,v}\ge-o(1)`$ suffices. The same reasoning on the left join from §4 just uses the zero buffers and $`A'_{b-1}\le d+d/16+o(1)`$.
* Whenever (9) extends a row, the B parent at the added column is unchanged. The gain $`e/8`$ over the old B of the child suffices. If (9) does not extend the row, the outgoing A step from the last changed parent in row $`j-1`$ to the unchanged child in row $`j`$ must be checked. The old-value branch was checked above. For a mark parent with $`j>b`$ its A is at most
```math
 2u_j+G_{j,v}+s_j-2E_i+o(1)
 \ \le\ A_{j,v}+e/8-2E_i+o(1)
```
at the comparison index $`v=m_{j-1}+1`$. Here $`G_{j,v}`$ exists by the turning step. This is strictly below the child's A. For $`j=b`$ the same conclusion uses $`P_b=0`$ and $`2u_b>8d+e/8`$. These are all the right joins since only one extra column is permitted per row.
* For A steps at $`v_0`$ into rows above $`b`$ from §4 the entering A of the child is at least $`2u_j-3e/2-o(1)`$, against a parent A at most $`2u_{j-1}-2e-d+d/16+o(1)`$. These steps are strict too.

The formula (8) gives heights bounded at each fixed depth, including the finitely many changes of formula near the joins. This proves the required diagonal and horizontal strict inequalities.

## 7. Conclusion

All of the construction uses fewer than $`T_0/q`$ original columns even with fixed enlarged buffers. The changed wall lies inside the hull. In the first two intervals this follows from a positive fixed normal margin in scaled units, and in the terminal interval the smallest inward displacement is at least $`(K+r_0)q^2`$. A sideways displacement $`O(q)`$ costs at most $`O(q^3)`$ at the other incident support. To see directly that the two incident comparisons suffice, the triangle of the vertex and its two neighbours is on the inner side of both lines, with perpendicular altitude of order $`q^2`$. Inside that triangle up to the opposite chord there is nothing to check. Farther inward one can use the convex hull of the same neighbours and a point of the disk interior lying along the inward bisector a distance comparable to $`D`$ away. Near the chord this includes all the stated displacements beyond it. Equivalently use the triangle with the bisector point and each of the two incident edges. The other changed rows have positive limiting depth. Every possible limiting unit neighbour is among the listed sites, by the six neighbours of an interior lattice position and the unit arc at a wall site, as in §3 of the cyclic note. Thus all distances involving changed sites exceed one. The remaining wall contacts form paths, which can be opened inside the hull from their ends, preserving all the strict inequalities. A contraction gives the contradiction.

The two uses of §2 have different functions. The first fixes all constants needed to spend the negative shift, including the number of rows and upper bounds in the last interval. The second permits a remaining positive shift as small as necessary after those constants are fixed. The second depth can be arbitrarily large without affecting the end checks.
