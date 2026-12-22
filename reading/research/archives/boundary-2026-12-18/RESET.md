> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/RESET.md) · source SHA-256 `1960fd3024e8272cd52af49d8835a0f824a51db6952d8fa2e6b3050d21326bb9`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A phase change on all the lower rows

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This combines [SPARSE.md](SPARSE.md) with a different comparison when all large jumps of phase have size bounded away from zero.

## 1. Statement

Take the cyclic globally minimizing polygons with strict filling from [PROOF.md](PROOF.md), $`q=D^{-1/2}`$, $`a=\sqrt3/2`$ and $`c q^2\le\delta_i\le C q^2`$ with $`c>0`$. Suppose we have all fixed full cyclic rows. In detail, for each fixed $`j\ge1`$ all $`k`$ sites of row $`j`$ exist for sufficiently large diameters, are distinct across rows and positions, and satisfy
```math
 x_{j,i}=p_i+(j/2+t_{j,i}) e_i+(ja+q h_{j,i}^{(D)})J e_i,\qquad
 \max_i|t_{j,i}/(2aq)-u_j|\longrightarrow0,
 \qquad |h_{j,i}^{(D)}|\le B_j<\infty.
```
The wall has $`u_0=h_{0,i}=0`$. A single subsequence for the limiting phases suffices. The errors in $`t`$ need not be $`O(q^2)`$. Write $`r_j=|u_j-u_{j-1}|`$, $`V_j=\sum_{l\le j}r_l`$. Then necessarily
```math
 \boxed{\quad u_1=0,\qquad \liminf_j r_j>0,\qquad
 V_j=O(j),\qquad
 \limsup_D\max_i h_{j,i}^{(D)}\ge c' j^2
 \quad\text{for every sufficiently large }j .\quad} \tag{1}
```
Here $`c'>0`$ is fixed. There is also a law with a bound on the probability of seeing these large heights, below.

For every convergent fixed-window limit the inequalities are those of [LIFT.md](LIFT.md), with $`z_{j,i}=h_{j,i}-V_j`$. In particular $`h_{j,i}\ge V_j`$. By §2 of [GROWTH.md](GROWTH.md) using $`F_i=2aq u_j`$ at the fixed top $`j`$, $`V_j=O(j)`$.

## 2. First row and short arcs

We explain the first-row input explicitly. Every vertex is blocked by one of the two incident first-row sites. Indeed $`p_i^*`$ is at distance $`O(q^2)`$ from $`p_i`$. An interior point at limiting distance one from it lies on the upper unit arc between the two first-row sites, by separation from the adjacent wall sites. This entire arc is at distance strictly less than one from one of those two sites, so a separate blocker is impossible.

Choose a blocker for every corner. If every first-row site is used, this amounts to a bijection. The estimates in (2)–(4) of the proof note then contradict the positive total curvature. Equivalently, for an individual occupied site, its height in physical units is
```math
 q h_{1,i}^{(D)}=\sqrt{1-(1/2-|t_{1,i}|)^2}-a+O(q^2).
```
For two consecutive used sites, horizontal separation first gives $`\Delta t\ge-O(q^2)`$ by bounded heights. If $`\Delta t`$ is at most $`acq^2/2`$ then their height difference in physical units is $`O(q^2)`$ by the displayed formula. This forces $`\Delta t\ge acq^2-o(q^2)`$, a contradiction. Thus consecutive used sites have $`\Delta t>acq^2/2`$, excluding an all-used cycle.

Unused sites are nonadjacent. In a run between unused sites the first used site is required to block its left endpoint, so $`t\le O(q^2)`$ there, and the last must block its right endpoint, so $`t\ge-O(q^2)`$ there. For the other two bounds use the signs across the unused site: the site preceding an unused one has $`t\ge-O(q^2)`$ and the one following it has $`t\le O(q^2)`$. The lower bound $`\Delta t\ge-O(q^2)`$ on both intervening steps gives $`|t|=O(q^2)`$ on all three. The monotone runs now give $`|t|=O(q^2)`$ everywhere. Consequently $`u_1=0`$.

There exist $`d_0>0`$ and $`L_0<\infty`$ such that every $`L_0`$ consecutive positions of the first row of any limit contain a height at least $`2d_0`$. Indeed horizontal separation gives
```math
 \Delta t_{j,i}/q^2 + \tfrac12(\Delta h^{(D)}_{j,i})^2
 \ge ja\delta_{i+1}/q^2 -o_j(1) .\tag{2}
```
Here $`\Delta t=o(q)`$ for fixed $`j`$, so its squared term is negligible. Apply this on row 1 with the just-proved endpoint bound and sum. All limit heights are nonnegative.

We use intervals of diverging length $`L`$ with $`q L\to0`$, and for every fixed $`j`$
```math
 \max_i |t_{j,i}-2aq u_j|=o(q^2 L). \tag{3}
```
These exist by diagonal selection. A uniformly sampled index of any such interval gives on passage to a weak limit a stationary law supported on the fixed-window limits. Under it
```math
 E_j=\tfrac12\mathbb E(\Delta z_j)^2\ge ja c \tag{4}
```
for every $`j`$, by (2)–(3). One can retain the normalized turns as well.

If $`\liminf r_j=0`$, infinitely many steps have $`2r_j<d_0/L_0`$ with one common sign in the column convention of the window note. Use $`L_0`$ such steps above row 1. At the last of those rows, at every column the ancestors in row 1 reached using just these turns and going straight at the other steps include $`L_0`$ consecutive positions. The total price is at most $`d_0`$. Thus there is a fixed row $`p`$ with uniform residual minimum at least $`d_0`$.

The stationary law just constructed satisfies the no-improvement condition of the window note. Here is a detail since the law need not have a generic sample. Realize a proposed simultaneous gain on the very intervals used to take that weak limit, first on independent long fixed blocks and then correcting the block interfaces by descending minima, as in §3 of the lift note. On the physical arrays one can first project the heights to the weak limiting inequalities on each fixed number of rows: raise residuals by taking the maximum with zero and the parent requests, from the bottom up. Each correction is $`o(1)`$ uniformly because the number of rows is fixed and the original inequalities have errors $`o(1)`$. At the top use this corrected value as well, returning to the physical one after strict interpolation. By weak convergence and boundedness, the average expected changes converge to those of the proposed rules up to the small cut losses. If a proposed rule is only known feasible on the limiting support, the mean extra cost of enforcing nonnegativity and descending minima inside blocks tends to zero, since this finite-window correction is continuous and zero there. Block variance makes all strict gains simultaneous on the interval.

At the ends, pass to a subsequence with convergent fixed end windows. Use the adaptive cuts and bounds from §3 of the lift note on the corrected arrays, with $`0<\eta<d_0`$ separated from the finitely many limiting values in the two end windows. Interpolate a small fixed fraction towards increasing positive constants just below $`\eta`$, keeping positive mean gains in all rows. This gives strict diagonal margins uniformly, including against the original sites at the top and ends after the $`o(1)`$ projection is undone there. The tangential corrections of the lift note have size $`O(q^2 L)=o(q)`$, with individual differences $`O(q^2)`$. They give strict horizontal gains by (2) or directly by the old-to-new difference of squared lengths. The first layer now clears a corner reflection as in the lift note. This proves the required no-improvement condition. The theorem of the sparse note gives a contradiction. We have proved $`\liminf r_j>0`$.

## 3. A common choice of phase for cyclic tests

Let $`b\ge2`$ be the first positive jump, and let $`v`$ have the sign of $`u_b`$, $`0<|v|=d<\min(r_b/4,1)`$. For all comparisons below choose **one and the same** new phase array
```math
 u'_j=v\quad(0\le j<b),\qquad u'_j=u_j\quad(j\ge b).
```
Thus $`V'_j=0`$ for $`j<b`$ and $`V'_j=V_j-d`$ for $`j\ge b`$. The new wall may have a sideways shift. The two prices in the residual height inequalities are now $`0,2r'_j`$ in the original order, with $`r'_b=r_b-d`$ and no other changes.

Fix a top $`n>b`$. Below it allow the entire cycle, including the wall, to move. At row $`n`$ freeze the heights (in new residual coordinates $`Z_n=z_n+d`$). Use nonnegative residual heights on all lower rows, including row zero, satisfying the new price inequalities. Use probabilities, rules and mixtures as in the lift note. We claim that for some stationary law from §2 there are nonnegative weights $`\lambda_0,\ldots,\lambda_{n-1}`$ not all zero such that
```math
 \sum_{j<n}\lambda_j E_j(Z)\le \sum_{j<n}\lambda_j E_j \tag{5}
```
for every such change, where the right side uses **original** horizontal energies, $`E_0=0`$. The law and weights may depend on $`n`$.

To see this, partition each large cycle into consecutive intervals of lengths between $`L`$ and $`2L`$ for the sequence chosen in §2. On each interval try to beat all the original mean energies by a fixed margin in height variables with the common new phases, leaving the top alone. Here are precise endpoint conventions for this finite test. Reserve $`n+2`$ sites at each end in each variable row at residual value zero, and impose the price inequalities with these ends. Include horizontal steps internal to the interval in the means. Since the original residual limits have $`z_n\ge0`$ everywhere, the actual new top residuals are $`\ge d-o(1)`$ uniformly. There is always a weak feasible assignment (all lower residuals zero). The variable values are bounded above by the top along a straight path or by a fixed zero end.

If all the intervals allow simultaneous gains bounded away from zero, combine their assignments. Crossings of the interval ends are feasible. Interpolate a sufficiently small fixed fraction toward residuals $`(j+1)d/(2n+2)`$ for all $`j<n`$ including the wall. All heights are now positive and all changed diagonal margins are strict at order $`q`$. Uniform boundedness retains positive gains. In each interval, include also the outgoing horizontal step into the next interval. This costs at most $`O_n(1/L)`$ in the means. Use the new offsets $`2a q u'_j+q^2 w_{j,i}`$, taking $`w=0`$ at the initial site of each interval and choosing the increments so that
```math
 \Delta w_{j,i} + \tfrac12(\Delta Z_{j,i})^2 -ja\delta_{i+1}/q^2
```
equals its positive interval mean with $`\Delta w`$ omitted. That mean is bounded away from zero by (2)–(3) and the retained energy gains. The increments sum to zero, are uniformly bounded and $`q^2 w=O_n(q^2 L)=o(q)`$. Horizontal distances now exceed one, as do changed diagonals. Other sites cause no obstruction: any limit of a site outside the specified rows near the moved patch has height at least $`na+a`$ by separation from the full limiting triangular rows and the unit upper arcs, as in the cycle note. The changed wall has a fixed positive inward displacement at scale $`q`$, its sideways displacement is $`O(q)`$, and the polygon's nearby supporting directions are within $`o(1)`$ of the common normal. Thus all moved sites are strictly inside the hull. This follows also by testing incident supports and taking limits of any other potentially violating supports using the normalized disk limit. Contract after the strict change, a contradiction.

It follows that on a subsequence we can choose one interval per polygon on which the supremum of the minimum gain over the rows is at most $`o(1)`$. Take the weak limit there as in §2. If a finite mixture of the proposed rules on the law has strictly positive gains, use independent fixed blocks with descending minima as in §2, setting the end buffers to zero before imposing the minima. Their total effect on bounded rows has width $`O_n(1)`$ at each end. This would beat the finite test on those intervals. Thus the convex set of expected gain vectors misses the open positive orthant and (5) follows by separation. The construction requires no mixing of different choices of leading phase.

## 4. A baseline and a global comparison

Use the feasible baseline
```math
 Y_j=(z_j-2d)_+\quad(j<b),\qquad Y_j=z_j+d\quad(j\ge b)
```
in the new residual coordinates, including $`Y_0=0`$ and the prescribed top. At the changed jump, $`Y_{b-1}\le z_{b-1}`$ on the straight edge. On the turning edge when $`z_{b-1}\ge2d`$ the price decrease is absorbed by the subtraction and otherwise the parent residual is zero.

Set $`L_* = \sum_{j<b}\lambda_j E_j`$. We claim $`L_*>0`$. If it vanishes and some earlier weight is positive, take one such row $`s<b`$, put all earlier rows to zero, independent values $`0,d`$ with equal probability on row $`s`$, and $`d`$ through row $`b-1`$ above it, keeping $`Y`$ from row $`b`$. The cost of the earlier rows is zero and the gain on $`s`$ is positive. If a weight at $`s\ge b`$ is positive, instead lower every baseline row below $`s`$ by $`d`$ with truncation at zero and independently subtract $`d`$ with probability $`1/2`$ on row $`s`$, keeping later rows fixed. This gains $`d^2/4`$ on $`s`$, preserving energies between $`b`$ and $`s-1`$. Both constructions contradict (5) in the indicated cases. Normalize $`L_*=1`$. We may select $`1\le s<b`$ with $`\lambda_s\ge c_1>0`$ uniformly in $`n`$ since the early energies are bounded. The second test also gives $`\lambda_j\le4/d^2`$ for $`b\le j<n`$.

For $`b<m\le n`$ and $`M\ge1`$ put $`H=2+M+2V_m`$. On rows $`j<m`$ apply the downward rule to $`Y`$,
```math
 Y\mapsto Y-\frac{1}{2H}\min(Y,d)(H-2V'_j-Y)_+ .
```
As in §3 of the window note this is increasing, nonnegative and feasible. Above and including row $`m`$ use $`Y`$. On each row $`b\le j<m`$ the change has a nonnegative effect on every squared difference. For an edge with old baseline endpoints $`l\le u`$, the gain of half squared difference is at least
```math
 \frac{d}{2H}(u-l)\,|[l,u]\cap[0,M]| .
```
Indeed the map expands by slope $`1+d/(2H)`$ throughout $`[d,M]`$ and has slope at least one above $`d`$. The only possible losses against the original law are covered by $`L_*=1`$. By (5) we have
```math
 \sum_{b\le j<m}\lambda_j\mathbb E[(u-l)\,|[l,u]\cap[0,M]|]\le 2H/d. \tag{6}
```

Let $`C_{s,i}^{(m)}`$ use top $`Y_m`$ and prices $`2r'_j`$ for turns. Increase row $`s`$ of the baseline at each position independently with probability $`1/2`$ to $`\max(Y_{s,i},\min(M,C_{s,i}^{(m)}))`$ and propagate increases by maxima. No higher value above $`M`$ changes, and no change is needed at row $`m`$ or beyond. The variance argument and (6) yield
```math
 \mathbb P(C_{s,0}^{(m)}\ge M)\le C_7\,(M+m)/M^2\tag{7}
```
for all sufficiently large $`M`$. Indeed the new expected energy on $`s`$ is at least $`M^2/16`$ times this probability if all its old values are at most $`M/2`$, while the upper weighted losses from $`b`$ through $`m-1`$ are bounded by (6). Constants are independent of $`n,m`$.

## 5. Tail bound in a stationary law

We can pass along $`n\to\infty`$ to a single stationary limit of these laws, retaining (4) and the closed support on the original fixed-window limits. The index $`s`$ can be taken constant. For each fixed $`m`$ the caps are continuous and (7) passes to strict upper tails, hence also to weak tails up to a fixed factor by decreasing the threshold. We use this law from now on.

Choose $`j_0\ge b`$ and $`\epsilon>0`$ with $`r'_k\ge\epsilon`$ for $`k>j_0`$. For every sufficiently large $`T`$, every $`j\ge j_0`$, and fixed $`F>0`$, we claim
```math
 \mathbb P\left(\max_{|i|\le F T} z_{j,i}\ge T\right)
 \le C_F (T+j)/T^2 .\tag{8}
```
Take $`m=\lceil 10(j+T)\rceil`$. By $`V_m\le Km`$ at least $`m/4`$ steps after $`j`$ have the same sign and $`r'_k\le R`$ for a fixed $`R\ge1`$. Suppose for now the sign is positive, the other case being a reflection. Choose $`\eta=1/(100R)`$ and $`0<\gamma<\min(1/10,\epsilon\eta/2)`$. Given an entry at $`x`$ of height at least $`T`$, use all starting positions $`x+2\eta T\le i\le x+3\eta T`$ on row $`s`$. A path of cost less than $`\gamma T`$ displaces by at most $`j_0+\gamma T/(2\epsilon)\le \eta T`$ through $`j`$, and leaves at least $`m/4-\gamma T/(2\epsilon)`$ of the specified steps after $`j`$ unused. Copy its suffix from the high entry at $`x`$ with up to $`4\eta T`$ additional turns to reach the same terminal site. Its baseline height is at least $`(1-\gamma-8R\eta)T>\gamma T`$. Thus all the starting positions have cap at least $`\gamma T`$. If $`|x|\le F T`$ they supply at least $`\eta T/2`$ such positions in $`[-(F+1)T,(F+1)T]`$. Their expected count is $`O_F(T(T+j)/T^2)`$ by (7) and stationarity. This proves (8).

In particular for the maximum $`B'_j`$ of $`z_{j,0}`$ on this limit support,
```math
 \mathbb E z_{j,0}^2\le C'(1+j\log(2+j)+B'_j).
```
Indeed integrate twice the height times the tail bound, using the trivial bound through $`\sqrt j`$, then $`Cj/T^2`$ up to $`j`$ and $`C/T`$ above $`j`$. The lower bound (2) of the window note applies by (4), without any positive minimum assumption. Consequently $`B'_j\ge c'j^2`$ at every sufficiently large $`j`$. The limit support lies among the original fixed-window limits, which proves the last assertion of (1).

Taking $`T=\alpha j`$ in (8) also shows for each fixed $`R'<\infty`$ that $`\max_{|x|\le R' j}z_{j,x}/j\to0`$ in probability and along dyadic $`j`$ almost surely. By monotonicity in the column convention this last convergence then holds almost surely for all $`j`$ (use the next dyadic row). This describes one selected law. It does not preclude the rare large clusters contributing most of its second moments.

The positive residual minimum required by the sparse note need not hold for this law in the original coordinates. In the modified coordinates the baseline does have a positive minimum above the first jump. But (5) compares to the **original** energies, and the finite loss in the earlier rows cannot simply be dropped in an argument localized on rare events.

## 6. Fifth powers for the within-row oscillation

There is a further consequence without any $`O(q^2)`$ hypothesis on the offsets. Put
```math
 W_j=\limsup_D q^{-2}\left(\max_i t_{j,i}-\min_i t_{j,i}\right)
```
allowing infinity. There is $`c_8>0`$ such that for all sufficiently large $`J`$ at least $`J/3`$ indices in $`[J/2,J]`$ satisfy
```math
 W_j\ge c_8 J^5 .\tag{9}
```

In fact take $`T=\beta J^2`$ with $`\beta>0`$ small and fixed. Clip all residuals at $`T`$ to get $`z^T`$. The price inequalities still hold. The integrated bound from (8) gives
```math
 Q^T_J=\mathbb E (z^T_{J,0})^2\le C'(1+J\log(2+J)+\beta J^2).
```
The first inequality of (2) of the window note, in its telescoping form before the energy lower bound, now gives
```math
 \sum_{j=1}^J \tfrac12\mathbb E(\Delta z^T_j)^2
 \le Q^T_J+2KJ\sqrt{Q^T_J}.
```
For any fixed $`\rho>0`$ this is at most $`\rho J^2`$ by choosing $`\beta`$ sufficiently small, then $`J`$ sufficiently large. Take $`L=\lfloor\nu T^2\rfloor`$ for a small fixed $`\nu>0`$. By (8), applied to row $`J`$ and at most $`2+L/T`$ translates of a window of radius $`T`$, the probability of any clipping in columns $`[0,L]`$ in that row is below $`1/4`$ upon choosing $`\nu`$ small and then $`J`$ large. There is no clipping on the same columns of earlier rows if there is none on row $`J`$. By stationarity and Markov's inequality there is a realization with no clipping there and total half squared differences over the $`L`$ steps and $`J`$ rows at most $`2\rho J^2 L`$.

On each row $`j`$ of this same rectangle the original untruncated sum of half squared differences is at least $`jacL-W_j`$, by (2) on physical patches passing to the support. This is a fixed-window implication individually for each $`J`$, regardless of how large $`L`$ is. Different rows may be translated in the column convention, which has no effect on this bound. Hence each $`j\in[J/2,J]`$ with $`W_j<acJL/4`$ contributes at least $`acJL/4`$ and there are at most $`8\rho J/(ac)`$ such rows. Choose $`\rho<ac/100`$ to obtain (9).

By the same reasoning at least $`J/3`$ of those rows admit a **single interval** of length $`L`$ with a total positive tangential drift of at least $`acJL q^2/8`$ along a sequence of the polygons. For this, count rows with total half squared differences below $`acJL/4`$ in the chosen rectangle, use (2) on approximants, and absorb the uniform little-oh at fixed $`J`$.
