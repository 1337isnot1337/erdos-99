> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/PRESSURE.md) · source SHA-256 `cc1b27a438a70b8177a87ee0f7166345909292917949fdcf0184389f46434413`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Force transfer across a strip with an incommensurate top

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This is a conditional exclusion. We use an unscaled limit at a uniformly selected boundary vertex, with the line of vertices at height zero. Height increases inwards. The finite force hypothesis is the bounded-total-load hypothesis considered at https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/ray-stress.md. We allow it to hold on a subpopulation. The result also applies to other families of forces.

## 1. Result

Use the strict optimizing polygons of [PROOF.md](PROOF.md). Denote their diameter by $`D`$, their vertices by $`P=\{p_i\}`$ in cyclic order and the open interior population by $`Y`$. Write $`n_j`$ for the inward bisector at $`p_j`$. All mutual distances are at least one. For edges $`e=xy`$ involving at least one member of $`Y`$ put $`g_e=(|y-x|^2-1)/2`$. A loading for index $`i`$ consists of nonnegative weights $`\lambda_e`$ on these edges. Write
```math
 F_x=\sum_y\lambda_{xy}(y-x),\qquad h_j=n_j\cdot F_{p_j}.
```
The following are the hypotheses on a **marked** index, for fixed $`T<\infty`$ and $`\epsilon_D\downarrow0`$:
```math
 F_y=0\quad(y\in Y),\qquad h_i\ge1,\qquad
 \sum_j h_j\le T,\qquad \sum_e\lambda_e g_e\le\epsilon_D. \tag{1}
```
The loadings can be different at all the marked indices. The marks can be any subset satisfying (1).

**Theorem.** Take a joint local weak limit of the packings and marks at uniform wall vertices. With probability one on the event that the origin is marked, there cannot be a unit triangular lattice $`\mathcal L`$ with both properties
```math
 \mathcal L+(m,0)\ne\mathcal L\quad(m=1,2,\ldots),\qquad
 S\cap\{y>H\}=\mathcal L\cap\{y>H\}
 \quad\text{for some finite }H .\tag{2}
```
Here $`S`$ is the limiting packing. In particular, by [TRACKS.md](TRACKS.md), if the lattice at infinity has no positive integer horizontal period, a marked origin requires uncovered contact sides at arbitrarily large heights in every contact subgraph reaching arbitrarily high. In the induced graph an uncovered side cannot belong to a triangular or simple quadrilateral face.

This extends an exclusion at a specific low cut in [CROSS.md](CROSS.md) to **every finite height** under the additional force hypothesis. The large-load case of (1) and the distinction between approximate and exact agreement in (2) are material. We give the strip argument first since it does not need a packing limit.

## 2. An abstract strip

All objects in this section are jointly stationary under horizontal integer translations, also shifting any integer indices. Work on an invariant event, with its conditional law. Take a locally finite set of unit-separated sites in a horizontal strip of bounded height, and unit edges within it. Designate two classes of anchored sites and call other sites free. Edges between anchors can be dropped. Suppose we have a family of nonnegative loadings $`\lambda^{(j)}`$, $`j\in\mathbb Z`$, all in equilibrium at every free site. Zero loadings are allowed. Assume
```math
 \lambda_e=\sum_{j\in\mathbb Z}\lambda^{(j)}_e<\infty\quad\text{on each edge}. \tag{3}
```
Restrict the graph to edges with $`\lambda_e>0`$ and their endpoints. Suppose there is a path between the two anchor classes. In particular the summed loading gives a positive weight on every remaining edge. Finiteness in (3) is pointwise. No integrability or uniform lower bound for these positive numbers is required.

**Strip obstruction.** The following anchor data are impossible. Take an invariant countable field $`F\subset\mathbb R`$ with a measurable enumeration as a set, a nonzero $`v\in F^2`$, and $`t\in\mathbb R`$ transcendental over $`F`$. The two classes of anchors have coordinates in
```math
 F^2,\qquad tv+F^2,\tag{4}
```
respectively. Under each integer shift $`v`$ stays fixed and $`t`$ changes only by an element of $`F`$. The field, parameters and classes may depend measurably on the sample. The field itself must be unchanged as a subset of the reals.

The main issue is that equilibrium need not be supported on any finite section. The next step produces a finite, possibly signed, extension for the tractions across each vertical line. The positivity in (3) will be used on the infinite graph.

## 3. Finite extensions at each cut

For integer $`i`$, split sites into $`x<i`$ and $`x\ge i`$. Write $`E_i`$ for the edges crossing from the first set to the second. The sizes of the $`E_i`$ have a common bound by separation and strip height. The trace of a loading is the vector of its weights on $`E_i`$. Define subspaces of $`\mathbb R^{E_i}`$:
* $`W_i`$ is the span of the traces of all $`\lambda^{(j)}`$.
* $`U_i`$ consists of traces of real signed loadings supported on finitely many edges having at least one endpoint on the left. They must be in equilibrium at all free sites on the left. No conditions are imposed on the right.

Almost surely at every cut,
```math
 W_i\subset U_i.\tag{5}
```
To see this, write $`c_j(i)`$ for the class of the $`j`$th trace in $`\mathbb R^{E_i}/U_i`$. For $`i<k`$, every finite linear relation among the $`c_j(i)`$ holds among the $`c_j(k)`$. Indeed use a finite left extension of the trace of that linear combination at $`i`$, and on edges with both endpoints at $`x\ge i`$ and at least one at $`x<k`$ use the original combination. This is a finite left extension at $`k`$. Equilibrium between the cuts holds because all crossing weights match.

In $`\ell^2(\mathbb Z)`$ consider the spaces
```math
 Z_i=\{(f(c_j(i)))_{j\in\mathbb Z}:\ f\text{ linear on }\mathbb R^{E_i}/U_i\}.
```
All sequences here are even in $`\ell^1`$, by (3) and nonnegativity. The relation just proved gives $`Z_k\subset Z_i`$ for $`k>i`$, by factoring the functional on the span of the classes. By stationarity their bounded finite dimensions have equal expectations. Hence almost surely all $`Z_i`$ coincide with one finite-dimensional space $`Z`$. Its law is invariant under the bilateral shift of the sequence index, since both the cuts and the loading indices shift together. If $`P_Z`$ is its orthogonal projection, the nonnegative diagonal entries have identical expectations and sum to the bounded dimension. Their expectations vanish. Hence $`Z=0`$ almost surely, proving (5).

All the linear spaces can be read measurably. For example, use increasing finite windows for $`U_i`$, take their eventual span in the finite trace space, and project the finitely many coordinate rows of the trace matrix to the orthogonal complement of $`U_i`$ on the edge index. Their row span in $`\ell^2`$ gives $`Z_i`$. Finite Gram matrices, rank tests and limits suffice. Finally the trace of $`\lambda`$ belongs to $`W_i`$ by finite dimensionality and convergence on $`E_i`$. Thus it has a signed finite left extension.

## 4. Differentiating the contact equations

Let $`K`$ be the field generated over $`F`$ by $`t`$ and all coordinates on the retained graph. Its transcendence degree over $`F`$ is finite. To prove this, take the free sites in $`-N\le x<N`$. Adjoin to $`F(t)`$ the coordinates of outside free neighbours. There are boundedly many of them, independently of $`N`$. The inside coordinates are algebraic over this field. Otherwise take a derivation differentiating one transcendental inside coordinate at speed one and fixing the base and outside neighbours. On this finite set of variables it can be extended by choosing a transcendence basis and differentiating the algebraic equations over it, by separability in characteristic zero. Anchor coordinates, including those inside, are fixed. For any edge at an inside free site the unit equation differentiated twice gives
```math
 (q-p)\cdot(-D^2q+D^2p)=|Dq-Dp|^2. \tag{6}
```
Sum with weights $`\lambda_e`$, counting each edge once. The left side vanishes by equilibrium and zero accelerations of the exterior neighbours and anchors. So the derivatives are constant along every incident edge. Each connected piece of inside free vertices has an outside neighbour or anchor. Otherwise a finite positive free equilibrium would exist, impossible by summing the scalar product of positions with forces, which gives the negative sum of positive weights. Thus all derivatives vanish, a contradiction. This gives the uniform transcendence degree bound on the increasing sequence of finite fields, hence on $`K`$.

Let $`V`$ be the real vector space of $`F`$-derivations of $`K`$ with values in $`\mathbb R`$ under the given inclusion of $`K`$. Its dimension is the transcendence degree just obtained. The covector $`l:D\mapsto Dt`$ is nonzero. To handle second derivatives choose a transcendence basis beginning with $`t`$ and assign each basis entry its specified real first derivative and zero second derivative. This defines consistent two-jets on $`K`$. Explicitly use the homomorphism to $`\mathbb R[s]/(s^3)`$ which sends a basis entry $`b`$ to $`b+sDb`$, fixes $`F`$, and at each algebraic extension lifts the given real root coefficient by coefficient. Both linear equations divide by the nonzero derivative of the minimal polynomial. The coefficient of $`s^2`$ is half the second derivative and is a quadratic form in the first derivatives. This use of formal jets does not require differentiating arbitrary real first derivatives as elements of the field.

Write $`a_p`$ for the **negative** second derivative at $`p`$. At both classes of anchors $`a_p=0`$ by (4). At every contact,
```math
 (q-p)\cdot(a_q-a_p)=|Dq-Dp|^2.
```
The construction and its finite-dimensional coordinates can be chosen measurably. Enumerate sites in bounded windows and use successive algebraic independence tests over the countable fields, followed by the first applicable polynomial with a simple root. Dependence means existence of a nonzero polynomial relation in a countable enumeration. Horizontal translation by an integer leaves the field $`K`$ unchanged, and identifies $`V`$ and $`l`$ canonically, even if one uses different ordered bases. This is where the transformation rule for $`t`$ is used.


## 5. A monotone sequence of quadratic forms

Orient each crossing edge $`pq`$ at the cut from left to right. Form the quadratic form
```math
 Q_i(D)=\sum_{pq\in E_i}\lambda_{pq}(q-p)\cdot a_p.\tag{7}
```
It does not depend on the choice of second derivatives, as long as the anchors have zero second derivatives. Indeed use a signed finite extension $`s`$ from (5). The right side of (7) equals
```math
 \sum_{pq:\,p_x,q_x<i}s_{pq}|Dq-Dp|^2.
```
To obtain this identity sum the scalar products of $`a_p`$ with the extended forces at the sites on the left. They vanish by equilibrium and the zero values at anchors. Internal edges yield the negative of the displayed sum, and crossing edges give (7). The identity implies in particular that the forms $`Q_i`$ are stationary under the field identifications just described.

Now use the **positive** weights $`\lambda`$ for the difference. For $`i<k`$,
```math
 Q_k(D)-Q_i(D)=
 \sum_{pq:\ i\le\max(p_x,q_x)<k}\lambda_{pq}|Dq-Dp|^2\ \ge0. \tag{8}
```
Indeed sum the scalar products with forces over the sites between the cuts. Edges entering from the left use $`a_q`$ at their right end, whose difference from $`a_p`$ produces the summand in (8). Edges exiting at the right contribute their left endpoint values and edges going straight over both cuts cancel. For an edge with both ends between the cuts both endpoints contribute. This includes vertical edges and all ties.

For some two cuts the difference in (8) is positive definite. The common kernel of the squared differences on all retained edges is zero. If $`D`$ is in it, $`Dp`$ is constant along a path joining the two classes of anchors, forcing $`(Dt)v=0`$. Hence $`Dt=0`$. Every component with an anchor now has zero derivatives. At this step, to avoid any unanchored infinite component, first restrict the graph in §2 to **components containing at least one anchor**. This selection is stationary, preserves a connecting path, (3) and all equilibria, and is made before forming the trace spaces and the field. Consequently all generators of $`K`$ have derivative zero. Finite dimensionality gives positive definiteness for a finite subfamily, hence for some interval of cuts.

Here is the contradiction. The numbers of positive and negative eigenvalues of $`Q_i`$ respectively cannot decrease and cannot increase with $`i`$. By stationarity they are constant almost surely, simultaneously over the cuts. A positive definite increase somewhere then precludes a kernel anywhere. For two nonsingular forms $`P\le R`$ of equal inertia the inverses on the dual satisfy $`P^{-1}\ge R^{-1}`$, with strict inequality if $`P<R`$. In fact $`M(s)=P+s(R-P)`$ has constant inertia and is nonsingular throughout by monotonicity, and
```math
 \frac{d}{ds} M(s)^{-1}=-M(s)^{-1}(R-P)M(s)^{-1}.
```
Thus $`Q_i^{-1}(l,l)`$ is a stationary nonincreasing real sequence, strictly decreasing across at least one pair of cuts since $`l\ne0`$. This is impossible. Apply any bounded strictly increasing function to see the contradiction without a moment assumption. This proves the strip obstruction.

## 6. Producing the loadings in the flat limit

Use (1), setting all weights to zero for the unmarked roots. The estimates here are related to the flow estimates of https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/dual-research.md. For each $`y\in Y`$ the disk of radius $`a=\sqrt3/2`$ about it lies in the polygon by the unit-side depth estimate. Thus $`(y-p_j)\cdot n_j\ge a`$, and $`h_j\ge0`$. For edges with length at most two this bounds the sum of magnitudes of the individual forces at the wall by $`2T/a`$. For longer edges use $`|e|\le 2g_e`$, costing at most $`2\epsilon_D`$. In particular
```math
 \sum_j |F_{p_j}|\le C_T.
```
Across any straight line the sum over crossing edges of $`\lambda_e`$ times the absolute projection of the edge on the line normal is at most $`C_T`$. Sum forces on one side, projecting on that normal, using equilibrium and cancellation internally. All crossing projections point the same way. The bound also gives $`\lambda_e|e|\le C_T`$ by a perpendicular cut at one edge.

Take a further subsequential joint limit for all the loadings indexed relative to the root by $`j\in\mathbb Z`$, with cyclic indices in the finite configurations. Associate edge weights to their endpoints in local windows. Compactness follows by separation, bounded counts and the weight bounds, using a diagonal extraction on enlarged windows, equivalently marked locally finite measures on endpoint pairs. Work in one common frame at the random root. Rerooting by a fixed integer step tends to the corresponding translation of positions and shift of loading indices, so the joint law is stationary. The limiting weights lie only on contacts. In fact for every $`\eta>0`$ all the edges of length $`\ge1+\eta`$ together have force magnitude sum $`O_\eta(\epsilon_D)`$, which prevents any loss of force through edges going to infinity. Edges involving the wall have their other endpoint off it by the depth bound. The limiting loadings $`\lambda^{(j)}`$ obey equilibrium at non-wall sites, and give vertical reaction at least one at $`(j,0)`$ if it is marked.

For each loading and every finite $`H>0`$,
```math
 \sum_{pq:\ 0\le p_y,q_y\le H}\lambda^{(j)}_{pq}|p_y-q_y|^2
 \le C_T H . \tag{9}
```
Apply the cut bound horizontally on finite sublists and integrate over heights, then exhaust. For clarity, these limit statements can be taken on almost surely convergent realizations of the subsequence in the local marked topology. A fixed finite list crosses the same cuts in the limit away from its finitely many endpoint heights. Alternatively choose finite boxes with no sites on their boundaries almost surely and apply weak convergence to the resulting finite constraints. The vertical square in (9) is from integration over the height span.

The sum over the loadings is finite **on every nonhorizontal edge**, almost surely. Indeed assign the terms of (9) to unit horizontal cells by the integer part of the midpoint abscissa. At cell zero the expected sum over all $`j`$ equals the expected sum over all cells for $`j=0`$, by stationarity and nonnegativity. This is finite by (9). Translate by all integers and use integer $`H\to\infty`$. At a non-wall site, infinite total on one horizontal edge would force infinite total also on the opposite horizontal edge by equilibrium of the finite partial sums and finiteness on all other edges. There is at most one horizontal edge on each side. Continuing in both directions gives a full horizontal unit row. This is the only possible obstruction to (3).

## 7. Application to an exact tail

Suppose (2) occurs with positive probability together with a marked origin. Condition on its invariant enlargement where (2) holds and there is at least one mark somewhere. We may take a common positive integer upper cut $`H`$ above which (2) holds, by restricting to a positive-probability invariant subevent. The lattice in (2) is unique by agreement on a half-plane. It can be read measurably, for example from its adjacent unit vectors high in the tail and a site there. It has no horizontal unit direction.

There is a highest full horizontal unit row, of height $`h`$, since the wall itself is full and any other full row differs in height by at least $`a`$. Its height and its phase modulo one are invariant under integer translations. Increase $`H`$ by three so $`H>h+2`$. Take the portion of the loaded contact graph with free sites $`h<y\le H`$, bottom anchors on the row at $`h`$, top anchors at $`H<y\le H+1`$, and all edges incident to free sites. This retains equilibrium at all free sites. An off-row site is at least $`a`$ vertically away from the full row, so contacts cannot skip over it. There are no full horizontal rows higher than $`h`$. By §6 the sum (3) is finite throughout the retained strip.

The graph with positive summed weights has a path from a bottom anchor to a top anchor. Start at a mark with its individual loading. Some incident edge has strictly positive upward force. At every subsequent site, equilibrium requires a strictly ascending outgoing edge with positive weight. Almost surely no such ascending path can remain bounded in height, by §4 of [FIELD.md](FIELD.md), which applies to all contacts. The path must pass through the row at $`h`$ and then exceed $`H`$. Use the part from that row to the first passage. We can restrict at the outset to components incident to anchors as in §5.

It remains to justify (4). We supply the argument including partial resonances. Choose a basis matrix $`M`$ for the oriented lattice in a fixed fundamental orientation interval. Write the phase in its basis coordinates as $`z\in\mathbb R^2/\mathbb Z^2`$. Conditional on $`M,h`$ and the lower-row phase, the law of $`z`$ is invariant under the addition of $`\alpha=-M^{-1}(1,0)^t`$. The subgroup of integer characters $`k`$ with $`k\cdot\alpha\in\mathbb Z`$ has rank at most one. Rank two would give an integer multiple of $`(1,0)`$ in the lattice.

If rank zero, $`z`$ has uniform law by its Fourier coefficients. If rank one, change torus coordinates by a unimodular integer matrix with first row a primitive vector along that subgroup. The new first step is rational and the second irrational. Conditional also on the first new coordinate $`z_1`$, a suitable power of the shift fixes that coordinate and translates the second by an irrational number, so the second has uniform law. The matrix and power may be selected on countably many events by the step vector, and the Fourier argument applies under the stated conditioning. In rank zero use the unchanged coordinates and condition also on their first entry.

Use the corresponding physical basis $`M'`$ and representatives in $`[0,1)`$ for the new torus coordinates. Take $`F`$ generated over $`\mathbb Q`$ by the entries of $`M'`$, the bottom-row height and phase, and $`z_1`$. The field as a set is invariant since the increments belong to the field of the matrix entries. Set $`v=M'(0,1)^t`$ and $`t=z_2`$. The change of $`t`$ also belongs to $`F`$. By conditional uniformity $`t`$ is almost surely transcendental over this countable field. The lower and upper anchors now satisfy (4), a contradiction. This proves the theorem.

The theorem does not prove that a positive fraction of roots can be marked with fixed $`T`$. It also does not promote approximate agreement to (2) in the presence of arbitrary contact faces.
