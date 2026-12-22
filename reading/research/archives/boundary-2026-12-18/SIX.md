> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/SIX.md) · source SHA-256 `23d97fe97a55ca68541bb271d97120dcdc5d47f91c1b1360c535f21b6e728473`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Six neighbours force a perfect lattice in the stationary half-plane

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This result concerns the **Delaunay** degree, irrespective of which neighbouring pairs are at distance one. It permits arbitrary length and angle errors consistent with separation and covering. It needs neither a bound on forces nor a rate on convergence of any layers.

## 1. Statement and consequence for the polygons

Let $`S`$ be a random unit-separated packing in $`y\ge0`$, stationary under horizontal integer translations. It contains $`W=\mathbb Z\times\{0\}`$. Assume there is no finite change deleting $`N`$ sites of $`S`$ and inserting more than $`N`$ sites at positive height with all distances involving at least one inserted site strictly greater than one. Extend $`S`$ by the standard triangular lattice below the wall, calling the extension $`S^+`$. Put
```math
 a=\sqrt3/2,\qquad \Lambda=\{(i+j/2,ja):i,j\in\mathbb Z\}.
```
Use any jointly stationary Delaunay triangulation, allowing triangles of circumradius exactly one.

**Theorem.** Almost surely, on the event that all vertices of $`S^+`$ have Delaunay degree six,
```math
 S^+=\Lambda .
```
In particular, on every invariant part of the law where $`S^+\ne\Lambda`$, there is positive mean count per unit horizontal length of Delaunay degrees different from six. One can take a bounded height depending on that subpopulation. Since a six-neighbour failure needs a side bounded away from unit length in the incident triangles, it has a fixed positive cost in the side error estimate below.

The prohibited change is impossible in **every** flat local limit of the strictly filled optimizing polygons of [PROOF.md](PROOF.md). In a bounded window the strict inequalities and positive heights transfer to the original finite configurations with the new sites inside the hull. If no wall site has been removed, spend one site of the gain to remove one. Reduce to the required cardinality and open any remaining paths of wall contacts at their ends as in that note. The contraction is a contradiction. The argument also prohibits a gain with strict distances only to retained sites, since the finite set of insertions can be dilated slightly with all external inequalities preserved.

The stationary law can thus be taken by averaging over any growing sequence of intervals of consecutive wall vertices, even if they occupy vanishing fractions of the perimeter. This assertion about limits uses the elementary compactness and convergence of the local frames in the proof note. Rerooting by one sends a subsequential law to its unit horizontal translate and loses at most two endpoints in the averages. Standard Delaunay ties in the resulting limit can for example be resolved by a fan at the lexicographically first site.

## 2. Area and side excess in the extension

Condition on all degrees six if the event has positive probability. The covering radius is at most one, since an uncovered point farther away would allow a strict insertion. This is automatic in the added lower half-plane, where the triangulation is perfect. Wall edges are Delaunay edges, with no other sites in their closed diameter disks. Delaunay triangles have sides in $`[1,2]`$, angles in $`[\pi/6,2\pi/3]`$ and area at least $`a/2`$. Write
```math
 E_T=|T|-a/2,\quad e_T=\sum_{\text{sides of }T}(\text{length}-1).
```
The first estimate we need is
```math
 \mathbb E\sum_{0\le x_T<1}(E_T+e_T)<\infty,\tag{1}
```
where $`x_T`$ denotes the abscissa of the barycentre. Here are details for the weaker strict-change assumption. Try a translate of the triangular lattice in the rectangle $`[-R+2,R-2]\times[1,R-2]`$, for integer $`R>5`$. Its count can be taken at least $`(2R-4)(R-3)/a`$ by the translate mean. All sites of $`S`$ within distance at most one lie in $`[-R,R]\times[0,R]`$, so this latter rectangle contains at least that many sites. Use all triangles meeting it. Distribute $`a/2`$ per triangle to the three vertices in proportion to angles. Each site in the rectangle receives $`a`$. All these triangles are inside the rectangle enlarged by two on every side, so the sum of $`E_T`$ over them is $`O(R)`$. Horizontal stationarity and increasing $`R`$ give the estimate for $`E_T`$ in (1).

The area bound follows using the largest angle in $`[\pi/3,2\pi/3]`$ and its two adjacent sides. Equality allows just $`(1,1,1)`$ and $`(1,1,\sqrt3)`$. Near the first triple positive first derivatives give $`e_T\le C E_T`$. Near the second, the neighbour across the long edge has $`E`$ bounded away from zero. Otherwise a limit has two $`2\pi/3`$ angles opposite that edge, contrary to the Delaunay condition. Away from both use compactness. Each neighbour is used at most three times and horizontal expectations can be counted at either barycentre by translation. This proves (1). In particular (1) applies with a possible bounded collar of the region added when summing integrals of the corresponding piecewise constant fields.

## 3. A common system of triangular coordinates

Develop the whole triangulation to unit equilateral triangles. Precisely, the continuous function $`F`$ on the plane is the identity on $`y\le0`$, and sends each face affinely to a positively oriented unit face of $`\Lambda`$ in corresponding cyclic order. The degree-six hypothesis makes continuation independent of the path, by the vertex circuits as in §4 of [SCALES.md](SCALES.md). It is a homeomorphism. Here is a justification. At any vertex the six sectors map in order to six sectors of angle $`\pi/3`$, and the same local invertibility holds on edges and faces. The inverse branches have a uniform local Lipschitz bound by the side and angle bounds, subdividing a short segment across the incident sectors. The straight segment in the target from zero to any point lifts from the origin by successive local inverses. If a lift stopped prematurely it would have a limit by the length bound and continue there. The endpoint of the lift varies continuously in the target, by finitely many local charts along each lifted segment. The resulting right inverse has open image by local invertibility and closed image by continuity of $`F`$ and of this right inverse. Its image is the full connected plane. Thus $`F`$ is bijective. This argument also gives uniformly bounded inverse distortion. It sends the upper half-plane to itself and the sites bijectively to the lattice nodes, since every equilateral face has only its vertices as lattice points.

Write $`V(x)=F(x)-x`$ and $`A=\nabla F`$. The displacement is stationary for horizontal integer shifts since the bottom half-plane fixes the normalization. The functions can be read measurably by continuation along finite triangle paths. We claim
```math
 \mathbb E\int_{[0,1]\times\mathbb R}
 (|\nabla V|^2+|\operatorname{sym}\nabla V|)<\infty . \tag{2}
```
Here and below the matrix norm can be the Frobenius norm. Apply the interior disk estimate (3) of the scales note on the disk of radius $`4R`$ about zero. The distance of $`A`$ to rotations is at most $`Ce_T`$ on $`T`$. The rotation obtained on the disk of radius $`2R`$ can be replaced by the identity at a constant cost factor, since the entire lower half-disk has $`A=I`$. Hence
```math
 \int_{[-R,R]\times[0,R]}|\nabla V|^2\le C\int_{B(0,4R)} e^2.
```
The expected right side is $`O(R)`$ by (1) and bounded side lengths. Divide by $`2R`$ and use stationarity for integer $`R`$. The symmetric part estimate follows from $`A^tA-I=O(e_T)`$ and expansion around the identity.

## 4. The translation far above the wall

There is a finite integrable vector $`b`$, invariant under horizontal integer shifts, with
```math
 \mathbb E\int_{[0,1]\times[h,h+1]}|V+b|\longrightarrow0,\qquad
 \mathbb E\sum_{\substack{p\in S,\ 0\le p_x<1\\h\le p_y<h+1}}|V(p)+b|\longrightarrow0
 \quad(h\to\infty). \tag{3}
```
For the first assertion, use $`d=(0,1)`$ and $`d=(1,1)/\sqrt2`$ separately. The derivative of $`d\cdot V`$ along a ray of direction $`d`$ is bounded in magnitude by $`|\operatorname{sym}\nabla V|`$. Thus from almost every basepoint the projected displacement has an integrable limit as ray parameter tends to infinity, using Fubini with (2), the Lipschitz bound from the wall and stationarity in unit strips. For either direction the limits agree for almost every pair of starting points. Indeed for any two fixed starting points at equal large ray parameters the difference of the displacements tends to zero in probability. The joining segment lies in a bounded window going up, in which the integral of $`|\nabla V|^2`$ tends to zero in expectation by (2) and stationarity. The variation of $`V`$ in such a window tends to zero in probability by Poincaré and the uniform Lipschitz bound, enlarging the window by one. This proves agreement by Fubini and a countable exhaustion. Take $`-b`$ to be the vector with these two projections. These common limits give its invariance and measurability. Integrating from infinity gives the first assertion of (3), bounded by a constant times the tail integral in (2). The second follows by averaging on small disjoint disks about the sites and using the same vanishing variation in bounded high windows. These conclusions apply on any invariant conditioning of positive probability.

If
```math
 m=\mathbb E\sum_{0\le x_T<1} E_T ,
```
then
```math
 \mathbb E b_y=m .\tag{4}
```
To see this, integrate $`1-\det\nabla F`$ on $`[0,1]\times[0,h]`$ and take expectations. The integrand on $`T`$ is $`E_T/|T|`$, so the result tends to $`m`$ by monotone convergence and horizontal stationarity. With coordinate subscripts for components we have in distributions
```math
 \det\nabla F-1
 =\partial_x(V_x-V_y\,\partial_y V_x)
  +\partial_y(V_y+V_y\,\partial_x V_x).
```
Use the product rule by smoothing, or integrate triangle by triangle with cancellation of the tangential derivatives of the traces. The horizontal derivative has zero horizontal mean by stationarity. The lower boundary term vanishes. On the upper edge the integral of $`b_y\partial_x V_x`$ has zero expectation by invariance, integrating horizontally. Take upper heights averaged from $`h`$ to $`h+1`$ to avoid derivative traces. By (3) and bounded gradients the remaining product with $`V_y+b_y`$ tends to zero in expectation. The lone $`V_y`$ contributes $`-\mathbb E b_y`$. This proves (4). Applied on invariant subevents, (4) shows $`b_y\ge0`$ almost surely.

## 5. A positive shift would give a strict gain

Suppose $`b_y>0`$ with positive probability. Restrict to an invariant event $`2\epsilon\le b_y\le B`$ with fixed $`0<\epsilon<1/20`$ and finite $`B`$. For a large integer $`m`$ consider the cut
```math
 h_m=b_y+(m-1/2)a .
```
There are exactly $`m`$ ideal rows from zero through $`(m-1)a`$. The mean count per horizontal unit below $`h_m`$ in $`S`$ is at most $`m+o(1)`$ **along a sequence** $`m\to\infty`$. To see this, the sites whose labels $`F(p)`$ are on these $`m`$ rows have mean count exactly $`m`$. The count can be taken either at $`p`$ or $`F(p)`$, by partitioning according to the integer horizontal displacement between their unit cells and using stationarity. A site counted below $`h_m`$ in any later ideal row must have $`|V_y(p)+b_y|\ge a/2`$. As $`m`$ ranges over $`[L,2L]`$ it can be so counted at most $`C|V_y(p)+b_y|`$ times, by the spacing of the cuts and the inequality $`p_y<h_m\le F_y(p)+b_y-a/2`$. All such sites have height at most $`B+2La`$. Summing (3) over the height strips gives total expected overcount $`o(L)`$ per horizontal unit. This proves the claim.

Use as a replacement the first $`m`$ rows of $`\Lambda+b-(0,\epsilon)`$, with a fixed positive extra mean count per horizontal unit supplied at their bottom, independently of $`m`$ for large $`m`$. Here are details.

* Their lowest height is at least $`\epsilon`$. The five-triangle construction of G. Kuperberg, K. Kuperberg and W. Kuperberg, https://arxiv.org/abs/math/0303366 §2.1, permits insertion of a point by a finite change near this lowest row. Use the coordinate version in [TRANSFER.md](TRANSFER.md) with $`0<d<\epsilon/4`$, $`t=d^2/10`$, $`f=t^2/10`$, iterating inside the central triangle until it rises at least two. It requires only that the affected lattice can move down by $`d`$. All distances stay at least one and the bottom height stays positive. Repeat at translates by a sufficiently large fixed integer period $`K`$, separated by more than ten from the other changes. Choose $`m`$ so large that the changes are below the top by at least ten rows. This gives an extra $`1/K`$ per unit length.
* An old site at or above $`h_m`$ can obstruct the replacement only within the first two units of height above the cut. If $`|V(p)+b|<\epsilon/10`$ there, its label belongs to row $`m`$ or higher. Compared with any new unchanged lattice site, the ideal vertical difference of at least $`a`$ is increased by $`\epsilon`$ before the error in $`V`$ is made. Thus the actual distance is strictly above one, using $`\sqrt{1+2a\epsilon+\epsilon^2}-\epsilon/10>1`$. The mean number per unit horizontal length of the remaining potentially obstructing old sites is $`o(1)`$ by (3), since $`b_y`$ ranges over a fixed bounded interval. Each can spoil only a bounded number of insertions by separation. Discard those insertions, including any at distance exactly one from such a site.

Take an integer horizontal interval of length $`L'`$ and delete the old sites below the cut inside it. Use the proposed sites within the interval after excluding width two at each end and making the indicated deletions at the top. The expected number inserted minus the number deleted is bounded below by
```math
 L'(1/K-o(1))-O_{m,K}(1)
```
along the sequence just obtained. Horizontal end and period errors here are bounded at each fixed $`m`$ even for random $`b_x`$, by counting full periods between the ends. First choose $`m`$ large, then $`L'`$ large, to obtain a positive gain on some sample. All distances to retained sites are strict and the new heights are positive. A slight dilation makes the internal inequalities strict as well. This contradicts the hypothesis.

We conclude $`b_y=0`$ almost surely. By (4) and (1) all triangles have area $`a/2`$, hence all are unit equilateral by the opposite-neighbour argument in §2. They propagate the standard lattice from the wall. This proves the theorem.


## 6. Uniform detection on long intervals

Here is a uniform consequence not requiring an ergodicity assumption. On a disk of radius $`R`$ measure the mismatch by
```math
 d_R(A,\Lambda)=\sup_{|x|\le R}|\min(2,\operatorname{dist}(x,A))-
                                     \min(2,\operatorname{dist}(x,\Lambda))|.
```
Fix $`R,\epsilon,\alpha>0`$. For the class of half-plane sets with the strict-change prohibition of §1, including individual nonstationary sets, there are $`N,L_0<\infty`$ and $`\beta>0`$ such that the following holds. If $`I`$ is an interval of $`L\ge L_0`$ consecutive integers and
```math
 \#\{i\in I:d_R(S^+-(i,0),\Lambda)\ge\epsilon\}\ge\alpha L ,
```
there are at least $`\beta L`$ vertices of Delaunay degree different from six with $`x\in[\min I,\max I+1)`$ and $`0\le y\le N`$. The assertion is simultaneous for arbitrary choices of Delaunay triangulation of each set.

If this failed take $`N,L_0\to\infty`$ and $`\beta\downarrow0`$ and use uniform roots on the offending intervals. There is a subsequential limiting stationary law of packings and triangulations. Indeed cover and separation give uniform bounds on counts in fixed boxes and all triangles have bounded diameter and area bounded below. Take local subsequences of point sets and closed triangles, keeping the incident lists on smaller boxes, then use diagonal compactness. Limits are triangulations by the angle and area bounds and local finiteness, and circumdisks remain empty of interior sites. This gives compactness also for the laws in the resulting local metric topology. A strict finite gain in a limiting set persists in sufficiently close sets by a finite buffer and its strict inequalities. The limiting law has no such gain. Any fixed box has probability tending to zero of containing a degree discrepancy, by counting possible root locations per bad vertex and allowing a bounded end error. Degrees pass to the limit by the bounded incident lists and separation. Thus the limiting law is supported on the exact lattice by §1. This contradicts the closed mismatch event of probability at least $`\alpha`$.

The theorem controls stationary limits and the density of defects. A single defect on a sparse sequence of windows is not excluded. The theorem gives no rate for the physical displacements of the sites in the finite polygons.
