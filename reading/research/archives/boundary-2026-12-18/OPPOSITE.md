> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/OPPOSITE.md) · source SHA-256 `f086dc5479623f1d8fcdf87c0c4f6e43501ca423f61370e5471ede35691a9281`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Opposite directed clearances

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Here the polygon is allowed to be irregular. The two tangential displacements have opposite signs in positive boundary order. No interior point is moved. This is a sufficient test for a contradiction, distinct from the radial profiles in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/radial-move.md, which have much smaller tangential displacements relative to the normal ones.

## Hypotheses and outcome

Use the strict minimizing polygons of [PROOF.md](PROOF.md), with vertices in positive order and interior points $`Y`$. Write $`n_i`$ for the inward bisector, $`\tau_i`$ for its clockwise quarter turn, $`\delta_i`$ for the turn at that vertex. Let $`s\to0`$, $`Ds\to\infty`$, and set
```math
 M=\left\lceil 10^6/s+10\sqrt{Ds}\right\rceil.
```
Call an interval positive at scale $`s`$ if throughout it
```math
 |y-p_i|\le1+4s,\quad y\in Y\quad\Longrightarrow\quad
 (y-p_i)\cdot\tau_i\le-1/4. \tag{1}
```
For a negative interval reverse the sign of the tangential coordinate in (1).

**Proposition.** There cannot be three diameter pairs $`(p_{a_j},p_{b_j})`$, $`j=0,1,2`$, in which both triples increase in positive cyclic order, with all four successive spacings at least $`4M`$, both spans $`o(D)`$, and with the following two intervals of the indicated signs:
```math
 [a_0-M,a_2]\text{ positive},\qquad [b_0,b_2+M]\text{ negative}. \tag{2}
```
The conclusion also holds with the two signs interchanged and the end margins reflected, by reversing orientation. The scale $`s=D^{-1/3}`$ makes $`M=O(D^{1/3})`$. The large numerical constant here serves only to simplify the proof.

## Matching the two arcs

Take
```math
 U_B=[b_0+M,b_0+2M-1],\qquad
 U_A=[a_1+M,a_1+2M-1].
```
For $`b\in U_B`$, every $`p_a`$ at distance at least $`D-4s`$ from $`p_b`$ has $`a\in(a_0-M,a_1+M)`$. Indeed by the disk limit all such $`a`$ are within $`o(D)`$ steps of $`a_0`$. In particular all the tangents in these two relevant regions are uniformly close to opposite fixed directions. If $`a\le a_0-M`$, then
```math
 \begin{split}
 M^2 &\le 2(p_a-p_{a_0})\cdot(p_b-p_{b_0})\\
 &= |p_a-p_{b_0}|^2+|p_{a_0}-p_b|^2-|p_a-p_b|^2-D^2
 \le 8Ds.
 \end{split}
```
The first inequality follows by expanding in side vectors, since one difference uses the negative and the other the positive boundary direction and both lengths in steps are at least $`M`$. This is impossible. If $`a\ge a_1+M`$ use the pair with subscript 1. Similarly for $`a\in U_A`$ the near-diameter partners all have $`b\in(b_1-M,b_2+M)`$.

The two lists of moved vertices, including the preceding outward portions, will be
```math
 A=[a_0-M,a_1+2M-1],\qquad
 B=[b_0+M,b_2+M].
```
The matching just proved puts every near-diameter partner of an outward site in the **inward** part of the opposite list. In particular there is no such pair of outward sites.

## The displacement on a list

Use local increasing indices $`1,\ldots,l`$, with the two outside neighbours numbered $`0,l+1`$. On $`A`$ give the first $`l-M`$ sites inward normal displacements alternating between $`3w,4w`$, where $`w=s/100`$. Give the final $`M`$ sites displacements alternating between $`-w,-2w`$. Write these signed displacements as $`v_i`$, with zeros at the two outside neighbours. Give the moved sites positive tangential displacements $`t_i`$ up to an error $`o(s)`$, of size $`(1+o(1))s`$ on the inward part and decreasing to zero on the outward part. The exact prescription is as follows.

Put $`e_i=4s(\delta_i+\delta_{i+1})`$ for steps $`1\le i\le l`$. Their sum is $`o(s)`$, since the total turn on an $`o(D)`$ arc is $`o(1)`$ by the disk limit and uniform near radiality. For $`1\le i\le l`$ set
```math
 t_i=s\min(1,(l+1-i)/M)-\sum_{j=i}^l e_j,\qquad
 t_{l+1}=t_0=0.
```
Thus $`-o(s)\le t_i\le s`$ and $`t_{i+1}-t_i\ge e_i-s/M`$ on these steps. The displacement vector is $`u_i=t_i\tau_i+v_i n_i`$. On $`B`$ reverse the traversal of that list and use the same prescription in the reversed tangent, with the inward normal unchanged. Its outward part is exactly $`U_B`$.

## Checks at the endpoint

On the step from $`i`$ to $`i+1`$ let $`e`$ be the original unit step vector in the traversal direction. At the ends the tangent differs from $`e`$ by angles $`\delta_i/2,\delta_{i+1}/2`$. For $`i\ge1`$ we have
```math
 e\cdot(u_{i+1}-u_i)\ge t_{i+1}-t_i-2s(\delta_i+\delta_{i+1})\ge -s/M,
 \qquad |u_{i+1}-u_i|\ge w-o(s).
```
The last inequality uses the normal component perpendicular to $`e`$, since consecutive normal displacements differ by at least $`w`$. Therefore the squared length increases by at least $`(w-o(s))^2-2s/M>0`$ eventually. On the entry step the projection alone is positive, since $`t_1\sim s`$. Nonconsecutive vertex distances were at least $`2-o(1)`$, so they remain strict on the lower side.

The norm of any displacement is below $`2s`$. Pairs with $`Y`$ farther than $`1+4s`$ thus stay clear. For closer pairs put $`z=y-p_i`$. On the inward portion,
```math
 z\cdot u_i\le -(1-o(1))s/4+(1+4s)4w<0 .
```
On the outward portion $`z\cdot n_i\ge a`$ and $`\min(t_i,0)\ge-o(s)`$ in the chosen traversal. Hence $`z\cdot u_i\le-aw+o(s)<0`$. All lower bounds to $`Y`$ are strict. All upper bounds to $`Y`$ also remain strict since its members have depth at least $`a`$.

For vertex pairs only original distances at least $`D-4s`$ require an upper check. A unit vector along such a pair points uniformly within $`o(1)`$ of the inward normal at the initial vertex, and similarly in reverse. Thus each inward displacement shortens the distance by at least $`3w-o(s)`$ to first order. Each outward one costs at most $`2w+o(s)`$. Whenever one endpoint moves, there is an inward displacement by the matching argument. The error after linearization is $`O(s^2/D)`$, giving strict upper bounds in every such pair.

Only contacts on paths of unchanged wall vertices remain. For clarity, the changed vertices can now lie outside the old polygon. Their upper bounds are strict. Move successive path endpoints a sufficiently small amount perpendicular to the remaining unit edge into the original polygon. All distances to the changed vertices that were strict remain strict by finiteness. Upper distances among points staying in the old polygon are automatic. After all lower distances have become strict, contract. This contradicts global minimality.

## Reading the test from a chosen string of blockers

In the case of turns $`O(1/D)`$ it is enough on the positive arc and one extra vertex at each end to have a chosen reflection blocker $`x_i`$ with
```math
 -1/2+10s\le (x_i-p_i)\cdot\tau_i\le-1/3. \tag{3}
```
Indeed in a local limit any point $`y`$ with $`|y-p_i|\le1+4s`$ other than $`x_i`$ must have horizontal offset tending to $`+1/2`$ by separation on the unit arc. It must then be $`x_{i+1}`$, since the latter has limiting abscissa between $`1/2`$ and $`2/3`$ in the frame at $`p_i`$ and height between $`a`$ and 1. But
```math
 |x_{i+1}-p_i|^2\ge 2+2(x_{i+1}-p_{i+1})\cdot\tau_{i+1}-O(1/D)
 \ge 1+20s-O(1/D)>(1+4s)^2 .
```
This proves (1) by contradiction. Reflection gives the other sign. No inference that the intervals in (2) must exist is made here.

## Agreement at the ends of most diameters

Here is an implication with **no regularity assumption on the turns**. Assume, as in the polygon reductions, that each vertex lies on at least one diameter. Choose any blocker $`x_i`$ at each vertex. Put
```math
 v_i=(x_i-p_i)\cdot\tau_i,\quad h_i=(x_i-p_i)\cdot n_i,
 \qquad r=\#\{i:x_i=x_{i+1}\}.
```

**Corollary.** Among unordered diameters there are at most
```math
 O\left(r\sqrt D + r^{2/3}D^{2/3}\right) \tag{4}
```
for which the two values of $`v`$ fail to have the same sign and both have magnitude at least $`1/3`$. Here a failure means that either the signs differ or at least one magnitude is below $`1/3`$. In particular if $`r=o(\sqrt D)`$, all but $`o(D)`$ diameters have agreeing signs and both magnitudes at least $`1/3`$. For turns $`O(1/D)`$, just $`O(r\sqrt D)`$ exceptions suffice. The constants need not be effective. This is a restriction on possible counterexamples, not a contradiction.

### Runs away from shared blockers

Write $`e_i=p_{i+1}-p_i`$, and
```math
 v_i^-=(x_i-p_i)\cdot e_{i-1},\qquad
 v_i^+=(x_i-p_i)\cdot e_i .
```
We have $`|v_i|\le 1/2+O(\delta_i)`$ and $`h_i=\sqrt{1-v_i^2}+O(\delta_i)`$ from the distances to $`p_i`$ and its two neighbours and the fact $`|p_i-p_i^*|\le\delta_i`$. Also
```math
 v_i^+>-1/2,\qquad v_i^-<1/2,\qquad v_i^+-v_i^-=2h_i\sin(\delta_i/2).
```
Indeed $`|x_i-p_{i-1}-e_i|<1<|x_i-p_{i-1}|`$ gives $`(x_i-p_{i-1})\cdot e_i>1/2`$. Reverse orientation for the other inequality.

Whenever $`x_i\ne x_{i+1}`$ we have uniformly
```math
 v_{i+1}^- - v_i^+\ge -C(\delta_i+\delta_{i+1})^2,\qquad
 v_{i+1}-v_i\ge \tfrac13(\delta_i+\delta_{i+1}). \tag{5}
```
For the first inequality put $`d=v_{i+1}^- - v_i^+`$, $`\Delta=\delta_i+\delta_{i+1}`$. The step $`x_{i+1}-x_i`$ has component $`1+d`$ along $`e_i`$, and perpendicular component bounded in magnitude by $`(1/\sqrt3+o(1))|d|+O(\Delta)`$, using the slope bound on the upper unit semicircle in the relevant range. If $`d<0`$ then $`d\ge-1-o(1)`$, so separation and $`(1+d)^2+(1/3+o(1))d^2\ge 1-o(1)`$ force $`d=o(1)`$. Substitution gives $`-2d\le O(d^2+\Delta^2)`$ and the result follows. Each conversion between a side tangent and the bisector contributes $`h\delta/2+O(\delta^2)`$ with positive sign to the increment of $`v`$. This gives the second inequality.

We use $`\delta_i\ge1/D`$ by the diameter through $`p_i`$, and $`\max\delta_i=O(D^{-1/3})`$ as verified below. Thus $`r\ge1`$ by (5). Split at shared blockers into $`r`$ increasing runs. Fix $`s=D^{-1/2}`$. In a run $`[l,b]`$, summing the first inequality in (5) gives
```math
 v_j^-\ge-\tfrac12+\tfrac23\sum_{l<i<j}\delta_i
 -O(\delta_l^2+\delta_j^2)\qquad(l<j\le b).
```
Use $`v_l^+>-1/2`$ and absorb each internal squared error into its own turn. The two remaining errors total $`o(s)`$. Consequently $`v_j^-\ge-1/2+10s`$ whenever $`j-l\ge20\sqrt D`$. In reverse order $`v_j^+\le1/2-10s`$ whenever $`b-j\ge20\sqrt D`$.

By the last conclusion on blocker strings of [TRANSFER.md](TRANSFER.md), the part of the run with $`-1/3<v_i<1/3`$ has bounded length. Discard this part, a further two neighbours, and $`O(\sqrt D)`$ sites at each end of the run. For every remaining $`v_i\le-1/3`$ the positive clearance condition (1) holds. Indeed another close point has to agree with $`x_{i+1}`$ by the same limiting separation argument as for (3). Yet
```math
 |x_{i+1}-p_i|^2>2+2v_{i+1}^-\ge1+20s.
```
For $`v_i\ge1/3`$ we have negative clearance. This partitions the polygon into $`O(r)`$ signed or discarded intervals, the discarded ones of total length $`O(r\sqrt D)`$.

### Short intervals seen from the diameter directions

Let $`H(\theta)`$ be the support function of $`K`$ after a translation killing its first harmonic. We give the estimate to account for vertices with possibly large diameter multiplicities. The mean of $`H`$ is $`k/(2\pi)`$. By the lattice lower bound and Oler's upper bound in [PROOF.md](PROOF.md), the area is at least $`\pi D^2/4-O(D)`$. The identities
```math
 2|K|=\int (H^2-H'^2),\qquad H''+H=\sum_i \delta_{\theta_i}
```
hold with unit masses at the outward side normals of angles $`\theta_i`$. Indeed on each vertex interval $`H`$ is a scalar product with a fixed point. At each side normal the derivative jumps by its side length, and the sum of the support distances times the side lengths is twice the area. Integration by parts gives the identities. By the isoperimetric inequality and the perimeter bound $`k\le\pi D`$, the mean is $`D/2+O(1)`$. Using the Fourier series with the first harmonic removed gives $`\int(H-\bar H)^2\le\frac14\int H'^2`$. Therefore
```math
 \int H'^2=O(D),\qquad H=D/2+O(\sqrt D)
```
uniformly, the second estimate by Cauchy-Schwarz.

An angular interval $`I`$ of length $`\alpha`$ meeting $`m`$ side normal angles, counted with endpoints, satisfies
```math
 D\alpha\le C\left(m+\big(D\int_I H'^2\big)^{1/3}\right). \tag{6}
```
In fact if $`m<D\alpha/12`$, then between a point in the first quarter and a point in the last quarter, away from the finitely many jumps, the derivative decreases by at least $`D\alpha/12`$, since $`H\ge D/3`$. Squaring and averaging over these points gives $`\int_I H'^2\ge cD^2\alpha^3`$. If $`m\ge D\alpha/12`$ the other term suffices. Applied to a vertex interval with just the two endpoint directions, (6) gives the maximum-turn bound used above. For a family of $`O(r)`$ disjoint intervals up to endpoints, with $`O(r\sqrt D)`$ total side normals, (6) and Hölder give total length times $`D`$ at most the quantity in (4). With $`\delta_i=O(1/D)`$ the intervals each have length at most $`O((m+1)/D)`$ directly.

Orient each diameter $`p_i-p_j`$ and list its angle in positive order. At that angle and the opposite one the two supporting vertices are unique. Each index thus increases in cyclic order, with repetitions, and makes one circuit. The angles of distinct ordered diameters are separated by at least $`1/D`$. To see this, for diameters $`p_i-p_j`$ and $`p_{i'}-p_{j'}`$ the two cross distances are at most $`D`$, so $`(p_i-p_{i'})\cdot(p_j-p_{j'})\le0`$. Their difference as vectors has length at least one, proving separation. Thus an interval of length $`\alpha`$ contains at most $`1+D\alpha`$ ordered diameters.

### Completing the count

First count directions with either endpoint in a discarded interval. Their number satisfies (4) by (6) on the corresponding intervals of support directions, or their translates by $`\pi`$. The remaining diameter angles can be partitioned into $`O(r)`$ groups with constant sign at each end, since both index lists proceed in order. Consider any group with opposite signs, and trim $`M`$ indices from either end of each of its two signed vertex intervals, paying again (4) in total. Here $`M=O(\sqrt D)`$. Partition also at the boundaries of the increasing runs if needed. If a run is macroscopic, to apply the proposition one must still ensure small spans.

The latter issue can be handled without extra cuts. In fact the maximum run length is $`o(D)`$. Fix $`\eta>0`$. The portion with $`|v|\le1/2-\eta`$ has bounded length by the same straight-row exclusion. The other two portions each have at most $`O(\eta D)+o(D)`$ sites by (5) and $`|v|\le1/2+o(1)`$. Let $`\eta`$ decrease to zero.

Start at the first ordered diameter of a surviving opposite-sign group. Take the first subsequent one with **both** indices at least $`4M`$ steps farther, if there is one. Repeat once. Obtaining three would contradict the proposition because we trimmed the necessary margins. Thus the group is a union of at most two consecutive subgroups in each of which some index spans less than $`4M`$. This follows by taking the last diameter before each restart and using monotonicity. On the angular interval from the first through last direction of each subgroup, one of $`H(\theta), H(\theta+\pi)`$ therefore sees at most $`4M`$ side normals. Apply (6) separately to the two types of disjoint intervals. Summation proves (4). No alternation assumption on the diameter graph was used.

The local frame diagnostics in [opposite_check.py](../../../../research/archives/boundary-2026-12-18/opposite_check.py) sample entry, transitions, intermediate and exit steps of the symmetric regular construction and bound the relevant chord errors. They do not certify the asymptotic deduction.
