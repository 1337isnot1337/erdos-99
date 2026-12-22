> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/CROSS.md) · source SHA-256 `376bfab6925f164d19c153ef9323b06de056bf814a7fc0dc3e12ecf1f3af785a`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Excluding a lattice starting at the second layer

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

The algebraic obstruction of [FIELD.md](FIELD.md) has a consequence uniform in the rotation and in the choice of the law. It permits errors in a finite strip. We cannot yet propagate the exclusion to arbitrary heights.

## 1. The uniform statement

Let $`\mathcal S`$ be the family of all unscaled local limits at vertices of sequences of the strict globally minimizing polygons of [PROOF.md](PROOF.md) with diameter tending to infinity. Axes are tangent along the outgoing side and inward, so the wall is $`W=\mathbb Z\times\{0\}`$ and every other site has height at least $`a=\sqrt3/2`$. The family can be empty. It is closed in the local topology by diagonal approximation, compact by separation, and invariant under horizontal integer translations by rerooting. One may metrize the topology by convergence on bounded sets of the functions measuring distance to the packing (capped at two). Separatedness gives a packing as every such limit.

Let $`S`$ have any stationary law supported on $`\mathcal S`$, where stationarity means invariance under horizontal integer translations. Let $`\mathcal M`$ be a random translate of a unit triangular lattice, coupled to $`S`$ with joint stationarity under the same translations. Its orientation may also be random. Write
```math
 p(\mathcal M)=\min\{d\in\mathbb Z_{>0}:\mathcal M+(d,0)=\mathcal M\},
```
with infinite value when the set is empty. There are absolute constants $`P<\infty`$, $`T>2a`$, $`\epsilon,c>0`$ such that
```math
 \boxed{\quad
 \mathbb P\{\exists z\in S:\ 0\le z_x<1,\quad
 2a+\epsilon< z_y<T,\quad
 \operatorname{dist}(z,\mathcal M)>\epsilon\}
 \ \ge\ c\,\mathbb P\{p(\mathcal M)>P\}.\quad} \tag{1}
```
The same assertion holds conditional on any invariant subpopulation, since the conditioned law also meets the hypotheses. The constants here are nonconstructive.

In particular the lattice at infinity of [TAIL.md](TAIL.md) can serve as $`\mathcal M`$. The estimate applies in wall coordinates and tests only actual sites. Missing lattice sites are not counted as discrepancies. The statement does not apply to an arbitrary comparison lattice separately selected in each short window, since the coupling must be stationary.

## 2. An exact crossing obstruction

Suppose a fixed orientation is given and $`\mathcal M\subset B=t v+F^2`$ as in §7 of the field note. Here $`F`$ is a countable real closed subfield of the reals, $`0\ne v\in F^2`$, $`t`$ is transcendental over $`F`$, and $`F`$ and the two classes $`A=F^2,B`$ are allowed to depend measurably on the sample, invariant or equivariant as appropriate under shifts of the root. This assumption holds for the phase laws used below.

Almost surely it is impossible for **all non-wall sites strictly above $`2a`$ to belong to $`B`$**. Suppose otherwise and restrict to that invariant event. In $`S`$ there is at least one occupied equilateral tip $`p=(i+1/2,a)`$. Here is a proof not requiring typical saturation. If no tip is occupied, each wall site has a single tangent by the unit arc test and §1 of the field note. Its horizontal offset is strictly between $`-1/2`$ and $`1/2`$. Consecutive offsets cannot decrease, by the slope bound for the wall profile in [WEDGES.md](WEDGES.md). Stationarity conditional on absence of tips makes them all equal almost surely. That contradicts the straight shifted row exclusion of [TRANSFER.md](TRANSFER.md). Alternatively, even a single two-sided nondecreasing sequence with some changes can be handled by stationarity as above.

By §§3–4 and 7 of the field note, the contacts of $`J\setminus(A\cup B)`$ contain a connected set extending arbitrarily far in both horizontal directions, at heights **between $`a`$ and $`2a`$ inclusive**. In detail an ascending path in the pinned set from a wall contact must meet $`B`$, and $`A`$ cannot touch $`B`$, so some intermediate vertex exists. Its component in that graph is infinite by the second derivative argument and has bounded height. Stationarity makes it unbounded both ways in the horizontal direction.

Every vertex $`(x,y)`$ of this set has distance at least one from $`p`$ and differs from $`p`$, which is in $`A`$. Since $`0\le y-a\le a`$, one has $`|x-p_x|\ge1/2`$. Any unit edge crossing the vertical line through $`p`$ would have to have endpoints at $`p_x\pm1/2`$ and heights $`2a`$. Both endpoints are in $`A`$, contrary to the choice of the set. This proves the exclusion, including the equality case. It suffices in this proof to assume membership in $`B`$ just for the sites of $`J`$ above $`2a`$.

## 3. Passing to approximate lattices

Suppose (1) fails for every choice. For integers $`n\to\infty`$, take $`P=T=n`$ and $`\epsilon=c=1/n`$. Condition on $`p(\mathcal M)>n`$. We may further take deterministic orientations for each $`n`$ with discrepancy probability at most $`2/n`$. Indeed conditional laws given orientation are stationary for almost every orientation, as one checks with a countable determining class of continuous test functions. Use a representative basis consisting of two adjacent unit vectors meeting at angle $`\pi/3`$. Pass to convergent bases, writing $`R_n`$ for their matrices and $`R`$ for the limit. Use the random phase $`\xi_n`$ in the standard torus $`\mathbb R^2/\mathbb Z^2`$, so $`\mathcal M_n=R_n(\xi_n+\mathbb Z^2)`$.

By compactness take a joint weak limit $`(S,\xi)`$ of the packing and phase. It is stationary for the limiting action with phase step $`\alpha=R^{-1}(1,0)`$ since the actions converge uniformly. Almost surely every site of $`S`$ above $`2a`$ belongs to $`\mathcal M=R(\xi+\mathbb Z^2)`$. Indeed the event of a site in $`(-L,L)\times(2a+\eta,L)`$ at distance greater than $`\eta`$ from the comparison lattice is open for fixed $`L,\eta>0`$, using the basis as a variable as well. In the approximating laws its probability tends to zero by covering the horizontal interval by boundedly many unit intervals and using stationarity. Take countably many such windows.

We must check that a collapse to a rational orientation in the limit cannot spoil §2. Write $`\nu_n`$ and $`\nu`$ for the marginal phase laws. If $`k\in\mathbb Z^2`$ has $`\widehat\nu(k)\ne0`$, the corresponding coefficients for $`\nu_n`$ are eventually nonzero, hence $`k\cdot R_n^{-1}(1,0)\in\mathbb Z`$ by stationarity. Two linearly independent such indices would imply that the nonzero absolute determinant of the two index rows is a horizontal integer period of every sufficiently late lattice, contradicting the choice of $`n`$.

Consequently the nonzero Fourier coefficients of $`\nu`$ are supported on a subgroup of rank at most one. If it has rank zero, the measure is uniform on the full torus. If it has rank one, choose a primitive generator of the containing line as the first row of an integral unimodular matrix. In these coordinates the law is a product of a measure on the first coordinate and uniform measure on the second, by Fourier uniqueness. Use these coordinates also in the uniform case, taking the identity. Write $`R'`$ for the new physical basis. If the first coordinate has a nonzero Fourier coefficient at a nonzero index, its translation step under the limiting action is rational. In the uniform case this rationality is unnecessary because the basis may instead be kept and the step belongs to the field of its entries.

Take $`F`$ to be the real algebraic closure in the reals of the field generated by the basis entries and the first coordinate representative. It is unchanged by the translation action since the basis already gives both components of the step. Take $`v`$ the second basis column and $`t`$ the second coordinate. Almost surely $`t`$ is transcendental over $`F`$, by the product law and countability. The class $`B`$ contains the whole comparison lattice and is invariant under integer translations. Thus §2 contradicts the limiting containment. This proves (1).

The argument leaves open a transition occupying more layers, as well as exact or near agreement with a lattice of small integer period. A sequence can have a single orientation and shift in the distant bulk and still fail the finite strip test required for an exclusion.

## 4. A local version and a strip of width one

In fact (1) holds for **every fixed $`T>2a+1`$**, with constants allowed to depend on $`T`$. A finite argument gives a restriction even without a proposed orientation. In any $`S\in\mathcal S`$ choose occupied first tips $`(l,a),(r,a)`$ where $`r-l\ge3`$. Form the finite set
```math
 C=\{z\in S:\ l-1\le z_x\le r+1,\quad 2a<z_y\le2a+1\}.
```
It is nonempty. It cannot lie in a class $`t v+F^2`$ as in §2, **even if that class is chosen after seeing the interval**. No measurability of this particular choice is needed. For example for any $`z_0\in C`$ both coordinates of $`z_0`$ are algebraic over the field generated by the differences $`z-z_0`$, $`z\in C`$, and the other coordinate of $`z_0`$. To get this consequence, if one coordinate were transcendental over that field, take its real algebraic closure as $`F`$ and the relevant coordinate unit vector as $`v`$.

To verify this form, take $`A=F^2`$, $`B=t v+F^2`$ and suppose $`C\subset B`$. For the empty set any choice is allowed. Start at an integer wall site $`i`$ with $`l+1/2<i<r-1/2`$, and ascend in $`J`$ by contacts. The first non-wall site is in the open interval in projection, since the tangent has offset at most $`1/2`$. Before rising over $`2a`$ the increasing path cannot cross or meet either endpoint line, by the barrier in §2. Specifically it could meet a tip only at its first step because no other non-wall heights are below $`a`$. Every other point in the closed height band $`[a,2a]`$ has horizontal distance at least $`1/2`$ from the endpoint line, and any crossing edge would be horizontal. By local finiteness a strictly ascending path in this bounded rectangle must leave it, and by §1 of the field note it can always take a next step. Thus it first passes above $`2a`$ at a member of $`C`$.

The selected path starts in $`A`$ and reaches $`B`$, so there is a member of $`J_*`$ in the rectangle. Its entire component there cannot escape by a horizontal move since even the possible horizontal crossing at $`2a`$ uses two sites in $`A`$. It cannot go down to the wall and cannot reach beyond the height band in a single step without meeting $`C\subset B`$. This is a finite component, contradicting the second derivative argument. This also proves nonemptiness, and the witness outside $`B`$ can be taken in $`J`$.

For the claimed refinement of (1), in §3 keep $`T>2a+1`$ fixed and send $`n`$ to infinity in the other parameters. This includes the whole strip $`2a<y\le 2a+1`$ strictly below the upper cut. Apply the local result to two occupied tips with separation at least three. Almost surely tips extend arbitrarily far on both sides by stationarity and §2, since the location of a first or last one would define a translation-invariant subprobability on the integers. The contradiction is unchanged.
