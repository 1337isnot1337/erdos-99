> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/CURRENTS.md) · source SHA-256 `025e3405f68a71ec421b809754c4036b68f31a16b8d5335639d57f5c8badde67`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A uniform bound over all force systems in one strip

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

We work at unit scale and write $`a=\sqrt3/2`$. The main point is an estimate for **sums of maxima**. Each location can use its own system of forces. We need no summable family of systems or common total-force bound. The generic vertical translation assumption in this argument is stronger than mere absence of an integer horizontal period.

## 1. The packing and the estimate

Take a horizontally stationary law of the local limits in [PROOF.md](PROOF.md). The full wall is $`W=\mathbb Z\times\{0\}`$. Restrict to an invariant event on which the following hold, for a fixed integer $`H>2`$.

* All sites at heights in $`(H,H+1]`$ are in a translate $`w+\Lambda`$ of a unit triangular lattice. With a fixed basis matrix $`M`$ for $`\Lambda`$, put $`F=\mathbb Q(M,w_x)`$. Assume $`w_y`$ is transcendental over $`F`$.
* For now, there is no other full horizontal unit row.

This includes the corresponding case of an exact tail with no nonzero dual lattice vector of integer horizontal component. Indeed the phase conditional on orientation is then uniform on the torus by the Fourier argument of §5 of [FIELD.md](FIELD.md). Almost every phase has the required independence by countability and the zero sets of polynomials. The point $`w`$ can be changed by lattice vectors and integer horizontal translations without changing the field or the transcendence assertion.

Use the strip graph with free sites at heights in $`(0,H]`$, bottom anchors $`W`$ and top anchors in $`(H,H+1]`$. Edges are contacts of length exactly one incident to at least one free site. Give edges arbitrary nonnegative weights $`\lambda`$ with
```math
 \sum_{q}\lambda_{pq}(q-p)=0
```
at free sites. It will suffice to require this on finite portions of the graph, as made precise below. For a wall site $`(s,0)`$ let $`h_s=\sum_{q}\lambda_{(s,0)q}q_y`$, and for integers $`i<k`$ let $`h[i,k)=\sum_{i\le s<k}h_s`$.

Almost surely there is a stationary set of good integer cuts of positive lower density in either direction, and finite constants $`C,R`$. These can be chosen with fixed constants on invariant pieces exhausting the law. If $`c_0<\dots<c_N`$ are any good cuts spaced at least $`2R+3`$ apart, then
```math
 \boxed{\displaystyle
 \sum_{j=0}^{N-1}\ \sup_\lambda
 \frac{h[c_j,c_{j+1})}{h[c_0-R,c_N+R+1)}
 \le C.} \tag{1}
```
A zero denominator contributes zero. The estimate is uniform in the number of cuts and the spacings. The weights are allowed to vary independently inside **each** supremum. Equilibrium is needed at free sites in $`[c_0-R,c_N+R]`$ only. The denominator may also be enlarged. In particular every good cut can have large local pressure in an individual loading only at a cost in the surrounding wall pressures. The conclusion is stronger than a bound for one loading summed over positions, which would be automatic.

## 2. Two local bounds at a cut

There is almost surely no infinite simple path following contacts at nonincreasing heights through a strip of free sites. Otherwise its vertical drops are summable, so its horizontal steps have magnitude tending to one, eventually have constant sign by separation, and differ in magnitude from one by summable amounts. Translating back along a sequence of returns of the whole sample produces the full horizontal row at the limiting height, as in §4 of the field note. That height is at least $`a`$. This contradicts the assumption on horizontal rows, including in the eventually horizontal case. Simultaneous recurrence for both directions follows from stationarity using a countable base of the local topology.

Orient every edge crossing a cut $`x=i`$ from $`p_x<i`$ to $`q_x\ge i`$, and call the set of those edges $`E_i`$. All cardinalities $`|E_i|`$ are bounded in terms of $`H`$ by separation. There is a finite neighbourhood of the cut in which equilibrium implies
```math
 \sum_{e\in E_i}\lambda_e\le C_i h[i-R_i,i+R_i+1). \tag{2}
```
Indeed start from the free endpoints at this cut and include all free sites reachable along nonascending contacts. This is a finite set by the preceding path exclusion and finite branching. At each free site the sum of the descending vertical forces equals that of the ascending ones. Summing in the downward set, or routing any one descending force through it, bounds the absolute vertical force on every nonhorizontal edge at the initial sites by the sum received at the bottom anchors. More explicitly for a given such edge start with its lower end and sum the vertical balances over all its free descendants, including this lower end if free. The upper end lies strictly higher. Every incoming contribution is nonnegative, and all outgoing contributions terminate at bottom anchors. Divide by the absolute vertical step for a bound on the weight. For a horizontal edge, follow a horizontal chain to its end. The chain is finite and the changes of weight are controlled by the incident nonhorizontal weights by horizontal equilibrium. All sites needed lie in a fixed neighbourhood depending on the sample and the cut. This proves (2).

We next choose a velocity $`V^{(i)}`$ for every cut. It is a solution on the entire strip of
```math
 (q-p)\cdot(V_q-V_p)=0\quad\text{on all edges},\qquad
 V_{W}=(0,1),\qquad V_{\rm top}=0 .\tag{3}
```
To construct it, differentiate the coordinate field over $`F`$ with $`D w_y=1`$. Use $`V_p=(0,1)-Dp`$. For the finitely many coordinates of the crossing endpoints first choose a transcendence basis over $`F(w_y)`$ from those coordinates, setting their derivatives to zero. The algebraic elements then have prescribed derivatives by implicit differentiation in characteristic zero. Extend to the other coordinates by extending the basis. This proves (3), with a finite local bound $`\max_{p\text{ endpoint at }i}|V^{(i)}_p|\le B_i`$. The choices on crossing endpoints can be stationary. For example use a fixed ordering relative to the cut and greedily take independent entries, computing algebraic derivatives by enumerating polynomial relations with nonzero derivative. The outputs at those endpoints are unchanged on translating by an integer, since adding rational constants to coordinates respects this procedure. The choices beyond them need not be stationary. All tests use countably many relations.

Use good cuts where $`R_i,C_i,B_i`$ are bounded by fixed constants, increasing $`R_i`$ to include all neighbours needed in (2). We can require the entire downward set to lie in the open bounds of this neighbourhood with two units to spare. By the ergodic theorem the good cuts have positive lower density in both directions on invariant events increasing to full probability as the constants increase. This uses only that the individual bounds are almost surely finite.


## 3. Force and velocity across two cuts

For any velocity $`V`$ satisfying (3) put
```math
 J_i(V)=\sum_{pq\in E_i}\lambda_{pq}(q-p)\cdot V_p.
```
One may use $`V_q`$ in the same formula. Between cuts $`i<k`$ with equilibrium,
```math
 J_k(V)-J_i(V)=h[i,k).
```
Indeed sum the scalar products of velocity with force on all sites in $`[i,k)`$. Internal edges give zero by (3), free sites give zero by equilibrium, and the bottom anchors give the displayed wall forces. This works for every choice of $`V`$. In particular a **different global velocity can be used for each second cut**.

Normalize the denominator in (1) to one. Write $`b_j=h[c_j,c_{j+1})`$ and use $`b_{-1},b_N`$ for the portions of the denominator to the left and right of the cut list. Thus $`\sum_{j=-1}^N b_j=1`$. Put $`F_j=\sum_{0\le l<j} b_l`$ and take $`V^j=V^{(c_j)}`$. Then
```math
 F_j=\phi_j+e_j,\qquad
 \phi_j=-J_{c_0}(V^j),\qquad e_j=J_{c_j}(V^j),\qquad
 |e_j|\le K(b_{j-1}+b_j),\quad 0\le j\le N. \tag{4}
```
Here $`K\ge1`$ is uniform by (2) and the endpoint bounds at good cuts. The list $`(\phi_j)_{0\le j\le N}`$ varies in a single subspace of dimension at most $`|E_{c_0}|`$, since only the loads across the initial cut are used. In contrast the full lists of loads within the strip may have arbitrarily many independent parameters. We have $`\sum_{0\le j<N}|\Delta \phi_j|\le 1+4K`$.

## 4. A finite-dimensional estimate

Let $`d`$ bound the dimension just obtained. There are numbers $`\mu_j\ge0`$ with $`\sum_{0\le j<N}\mu_j\le 2d(1+4K)`$ such that $`|\Delta\phi_j|\le\mu_j`$ simultaneously for all normalized loadings. Indeed choose from their difference lists an independent system with determinant at least half the supremum of the absolute determinants in coordinates on the span. This supremum is finite by the variation bound. By replacing one column at a time, the coefficients of any list in this basis have magnitudes at most two. Take twice the sum of the absolute values of the basis lists. The zero-dimensional case uses zero.

For a fixed $`j`$ and $`0\le r\le m_j=\min(j,N-1-j)`$ put
```math
 B_r=\sum_{s=j-r}^{j+r} b_s,\qquad U_r=\sum_{s=j-r}^{j+r}\mu_s .
```
Use also $`B_{m_j+1}`$ with the two end terms as necessary. For $`1\le r\le m_j`$, (4) gives
```math
 B_{r-1}\le B_r\le U_r+K(B_{r+1}-B_{r-1}).
```
Indeed only the four masses at and immediately outside the two ends enter the error estimate. With $`\theta=K/(1+K)<1`$ iterate this for $`r=1,3,5,\ldots`$. It gives
```math
 b_j\le \theta^{\lceil m_j/2\rceil}
       +(1-\theta)\sum_{l\ge0:\,2l+1\le m_j}\theta^l U_{2l+1}.
```
The bound is independent of the loading. Summing it over $`j`$ proves (1), for example with the constant
```math
 C=\frac{4}{1-\theta}+2d(1+4K)\left(3+\frac{4\theta}{1-\theta}\right).
```
Indeed each $`\mu_s`$ occurs at most $`4l+3`$ times at the indicated radius. This argument also bounds (1) for any collection of loadings obeying just the estimates in (4).

## 5. Strength and limitations

If there are $`N`$ blocks, at most $`C L`$ of them can each admit a loading with block pressure positive and total at most $`L`$ times that block pressure. Thus for any sequence $`L=o(N)`$ the exceptional blocks have zero limiting fraction. All constants may depend on the strip law and height. Long gaps between good cuts are included as whole blocks in (1). To pass to a fraction of **sites**, take the cut list by scanning from the left and always keeping the next eligible cut, skipping the fixed spacing. Apart from a set of sites of arbitrarily small upper density, the resulting blocks have bounded length. Indeed recurrence of good cuts and the ergodic theorem imply that a site with no good cut in one of two fixed long adjacent intervals has small frequency as their lengths increase. This argument works for intervals expanding symmetrically about the origin. Consequently the same zero-fraction conclusion holds for sites when the interval contains a number of sites of order $`N`$, allowing omission of end blocks.

The estimate excludes loading systems concentrated at a positive density of individually prescribed locations. It allows diffuse pressures, including pressures comparable to a constant at most sites. It does not show that the exposed part of a general limiting packing consists of a strip with the stated anchors.


## 6. Other full rows in the exact strip

For (1) the exclusion of other full horizontal rows can be dropped in the generic phase case. Here assume that conditional on $`M`$ and the phases and heights of all full horizontal rows in the bounded strip, the vertical parameter is still transcendental over the field obtained by adjoining those data to $`F`$. This holds in particular in the no-resonance case, since the full-row data, with horizontal phases modulo one, are invariant under integer translations. Use a cut-off $`H`$ above all full rows and with the same upper hypothesis. The exact generic tail permits such a choice by splitting into countably many cases.

Choose (3) by the same derivation, fixing all coordinates of these full rows before subtracting the derivative from the vertical velocity. Thus all their sites have velocity $`(0,1)`$. Horizontal edges in these rows have zero contribution to $`J_i`$, irrespective of their loads. In building the downward set in §2, omit all horizontal edges on full rows. The remaining graph has no infinite simple nonascending path. The argument there forces such a path to approach a full row. Separation forces it eventually to lie on the row itself, which is impossible after the omission. The descending vertical balance is unchanged and controls every nonhorizontal edge as before. Horizontal chains at other heights still end. Thus (2) holds for all crossing weights **except** the omitted horizontal edges. This suffices in (4). This observation concerns exact equilibrium in the limit. A sequence of very large forces on almost horizontal edges needs separate control in a finite approximation.

## 7. Passing to loads of the finite polygons

Here retain the exclusion of other full rows and fix a particular limit sample and finite good cut list as in §§1–4. Suppose finite polygons converge on bounded windows to this sample. Use the usual weights on all pairs with at least one interior endpoint, nonnegative and in equilibrium on the interior, and write
```math
 G=\sum_{xy}\lambda_{xy}(|y-x|^2-1)/2,\qquad
 h^{D}_s=\sum_{y}\lambda_{p_s y}(y-p_s)\cdot n_s
```
with $`n_s`$ the inward unit bisector. Normalize so that $`h^D[c_0-R,c_N+R+1)=1`$ and require $`G=o(1)`$. Then (1) holds for these finite forces with an additive $`o(1)`$ for this fixed list, uniformly for any family satisfying a common bound tending to zero on $`G`$.

For detail, first near each good cut use the finite downward sets in §2 including horizontal chains. Every limiting contact from these free sites which is nonascending goes to that set or a bottom anchor. Every other pair at a site of the set either goes strictly upward in the limit or has total absolute force $`o(1)`$ as part of the noncontact error. For the latter assertion, pairs of length at least $`1+\epsilon`$ contribute at most $`C_\epsilon G`$ in total magnitude, and a fixed finite list of sites has finitely many possible near neighbours by local convergence. The lower bound $`a`$ on the projection to the normal at each old wall site bounds the bottom weights by the normalized bottom loads.

For a limiting strictly descending edge, sum the vertical equilibrium equations over the downward set of its lower end as in §2. All outside neighbours along limiting contacts lie strictly higher than their free neighbours inside, or are bottom anchors. Thus the weight of this edge is bounded, with a bound proportional to the local bottom load plus $`o(1)`$, since its vertical projection stays bounded below in magnitude. For a limiting horizontal chain the nonhorizontal incident weights are now bounded. The horizontal force components along the chain are therefore bounded from its end inwards by horizontal equilibrium, and the horizontal projections tend to unit magnitude. The crossing weights at every listed cut are bounded in this way.

Within the whole cut interval, sum the vertical equations over sites at heights $`(0,H]`$ in the limiting coordinates with abscissa in $`[c_0,c_N)`$, using the corresponding labels in the finite packings. The sections at the two cuts and the bottom give bounded total force. Every limiting contact to the top within this interval is strictly ascending and thus has bounded weight. To bound all remaining weights, sum the scalar products of these equilibrium equations with the positions in the local frame. Each internal pair contributes $`-\lambda_{pq}|q-p|^2`$. The external terms are bounded since positions on this fixed set are bounded and all crossing terms are controlled. Consequently all internal weights are bounded as well.

Pass to a subsequence for these weights, the cut neighbourhoods and the bottom loads. The limiting equations in the cut interval are exact, and the bound (2) holds at the listed cuts with the same neighbourhood constants, increased by an absolute factor if necessary. Only the limiting contact graph remains. The proof in §§3–4 requires no equilibrium outside the interval once (2) is available. For the suprema choose one near-maximizing system for each of the finitely many blocks and take a common subsequence. This proves the stated uniform conclusion.

In particular consider a uniform root on a polygon where a positive fraction of vertices have individual systems of equilibrium with $`h_i^D=1`$ and $`G=o(1)`$ uniformly. On the event of an exact generic upper lattice with no additional full rows, a marked root with these data cannot have total pressure bounded independently of $`D`$. More quantitatively, take any $`L(n)=o(n)`$, $`L(n)\ge1`$. The fraction in a sample of the limiting strip admitting ratios of order $`1/L(n)`$ on growing windows is controlled by §5. The order of limits in the finite statement above is first $`D\to\infty`$, then the window size tending to infinity. There is no uniform rate in $`D`$.
