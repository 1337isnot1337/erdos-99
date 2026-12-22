> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/TIMEBLOCKS.md) · source SHA-256 `c82973417f06680505281461fb7b06131f25722a90fdc81c91e95e204cd35202`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A curvature bound from successive groups of rows

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Assume the complete rows with common scaled shifts and bounded scaled heights of §1 of [THRESHOLD.md](THRESHOLD.md). Retain the definitions there of $`a,c_*,C_*,q,r_j,V_j`$. Let
```math
 v=\liminf_{m\to\infty} V_m/m,\qquad b=143/125=1.144.
```
Then
```math
 0<v<\sqrt{a C_*/(2b)}. \tag{1}
```
For this conclusion we need only the variation bound and the positivity of $`v`$ from [RESET.md](RESET.md). Combining (1) with the uniform lower bound for $`r_j`$ in §3 of the threshold note **excludes $`C_*/c_*\le 1.144`$**. This improves the range 1.002 from the simultaneous disjoint construction there.

We can weaken the upper curvature assumption in (1). For each fixed $`m`$ take the lengths $`L_D`$ in §4 of the threshold note for rows through $`m`$, then a fixed choice of partition of each cycle into intervals of lengths in $`[L_D,2L_D]`$. It suffices that $`C_*`$ bound the limits of the mean normalized turns on those intervals, for each $`m`$ in a sequence realizing $`v`$. The lower bound $`c_*`$ used for the final ratio still applies on arbitrary growing intervals.

## Using a later starting point in the sum of energies

Argue by contradiction with $`a C_*/2\le b v^2`$. We first analyze the fixed-$`m`$ stationary laws obtained on arbitrary intervals of the partitions above. Write $`A`$ for $`a`$ times the limiting mean of $`\delta_i/q^2`$ on such an interval, so $`0<ac\le A\le 2 b v^2`$. Use side indexing with a child reached by keeping the index or subtracting one. Write $`z_j=h_j-V_j\ge0`$ and $`Q_j=\mathbb E z_{j,0}^2`$, $`\mu_j=\mathbb E z_{j,0}`$. We use the horizontal half mean squared difference $`E_j\ge A j`$ and the diagonal inequalities, as in (3) of the threshold note. In particular for $`0\le t\le s\le m`$,
```math
 Q_s+2(V_s-V_t)\mu_s\ \ge\ Q_t+\sum_{t<j\le s} E_j\
 \ge\ \frac{A}{2}\big(s(s+1)-t(t+1)\big). \tag{2}
```
Indeed the two children $`x,y`$ of a parent of residual $`u`$ satisfy $`x\ge u,\ y\ge u-2r_j`$ in one order. Taking expectations of $`x(y+2r_j)\ge u^2`$ gives $`Q_j-E_j+2r_j\mu_j\ge Q_{j-1}`$, and $`\mu_j`$ is nondecreasing.

With $`M=V_m`$ and $`B=M-V_s`$, the height available at row $`s`$ for propagation at unchanged height to both children at every later step is
```math
 C_{s,i}=\min_{0\le d\le m-s} h_{m,i-d}\ \ge\ M+(z_{s,i}-2B)_+ . \tag{3}
```
Whenever $`V_t\ge B`$ we get
```math
 \mathbb E C_{s,0}^2 \ge M^2-4B(M-V_t)
      +\frac A2\big(s(s+1)-t(t+1)\big). \tag{4}
```
In fact for $`z=z_{s,i}\le 2B`$ we have $`z^2+2(V_s-V_t)z\le4B(M-V_t)`$. Above $`2B`$ the derivative of $`(M+z-2B)^2`$ is at least that of $`z^2+2(V_s-V_t)z`$, since $`V_t\ge B`$. Now use (2). We also always have $`\mathbb E C_{s,0}^2\ge M^2`$.

Take the sequence $`m\to\infty`$ with $`M/m\to v`$, and use a fixed integer $`N=5000`$. For $`i=0,\ldots,N-1`$ put
```math
 x=i/N,\quad y=\tfrac74(1-x),\quad s_i=\lfloor mx\rfloor,\quad s_N=m,
```
and set
```math
 d_i=
 \begin{cases}
 1 & x<0.7,\\
 \max\{1,\ 1-4(1-x)(1-y)+b(x^2-y^2)\}& x\ge0.7 .
 \end{cases}
```
Uniformly over the empirical laws,
```math
 \frac{\mathbb E C_{s_i,0}^2}{(A/(2b))m^2}\ge d_i-o(1). \tag{5}
```
The constant bound follows from $`M`$. For $`x\ge0.7`$ use $`t=\lfloor my\rfloor`$. Then $`1-x<y<x`$ and $`V_t/m\ge v y-o(1)`$, $`B/m\le v(1-x)+o(1)`$, so $`V_t\ge B`$ eventually. The first two terms on the right of (4), divided by $`m^2`$, are at least $`v^2(1-4(1-x)(1-y))-o(1)`$. The coefficient of $`v^2`$ is positive, and $`v^2\ge A/(2b)`$. This proves (5).

## Counting contributions from a group of consecutive rows

Make the new phase equal to $`u_m`$ on every lower row including the wall as in §4 of the threshold note. For a single group $`[s_i,s_{i+1})`$ of $`k_i=s_{i+1}-s_i`$ rows, choose one residue modulo $`k_i+1`$ uniformly. Put a mark of height $`C_{s_i,l}`$ at each index $`l`$ in that residue class on row $`s_i`$. Propagate each height unchanged to both children at each later step, taking maxima in overlaps. Use zero before row $`s_i`$ and wherever no positive height is requested. Keep the top fixed. This satisfies both diagonal inequalities, in view of (3) and the definition of $`C`$.

Within the group itself the descendants of each mark form an interval of length at most $`k_i`$, separated from each other marked interval by at least one zero. The expected energy on **each** of these rows is therefore $`\mathbb E C_{s_i,0}^2/(k_i+1)`$. After this group the marked intervals may merge freely. We use no credit for those later energies.

The integer calculation in [timeblocks_check.py](../../../../research/archives/boundary-2026-12-18/timeblocks_check.py) gives
```math
 \sum_{i=0}^{N-1}\frac{2b(i+1)}{N^2 d_i}
 \le \frac{9996827346}{10^{10}} <1 . \tag{6}
```
It rounds each rational summand upward to a multiple of $`10^{-10}`$ before adding. Take probabilities $`\pi_i`$ strictly above the individual summands, summing to one. Mix the $`N`$ constructions with these probabilities. For $`s_i\le j<s_{i+1}`$ the expected energy divided by $`A m`$ is at least
```math
 \pi_i\frac{d_i-o(1)}{2b}\frac m{k_i+1}
 > (i+1)/N\ \ge j/m
```
for all sufficiently large $`m`$ of the chosen sequence. The margins in this normalized estimate are uniform since $`N`$ is fixed.

## Finite comparison

Fix such an $`m`$ and let the diameters tend to infinity. The probabilities, the depth and the new phases are now common across the cycle. Use the actual top heights in (3). They are bounded and at least $`V_m-o(1)`$ by the original diagonal inequalities. On each partition interval use independent choices of group and residue on consecutive blocks of a fixed large length $`R`$. Discard marks that could propagate outside their own block through row $`m`$, also reserving a zero column at both ends of each block on the variable rows. Leave a remainder of less than $`R`$ unused. Only $`O_m(1)`$ columns per block can change relative to a full-line test. For each row the loss in the normalized expected energy is $`O_m(1/R+R/L_D)`$, including edges crossing the cuts. The full-line means use continuous functions of a fixed finite window and the residue averages. Consequently all sufficiently large diameters have the required positive margin in expectation uniformly on all partition intervals, by extracting an empirical law on any violating sequence. Choose $`R`$ large first. The variance on each interval is $`O_{m,R}(1/L_D)`$ by boundedness and independence, so a simultaneous choice for all the finitely many rows exists separately on each interval. The reserved zeros ensure compatibility.

Interpolate the changed heights a small constant fraction toward the increasing positive constants $`(j+1)V_m/(2m+2)`$ below row $`m`$. This keeps the mean margins, gives strict diagonal margins at order $`q`$ and moves the wall into the polygon. The common leading shift $`2a q u_m`$ admits tangential corrections of size $`O_m(q^2 L_D)=o(q)`$ by summing the local differences from the interval mean, including the final outgoing step as in §5 of the threshold note. This gives strict horizontal gains at order $`q^2`$. The same neighbour and containment argument there applies. A contraction then contradicts global optimality.

The argument uses the existence of all the complete rows at this scale. It gives no such existence assertion for a general strict filling.
