> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/CHANNELS.md) · source SHA-256 `db081e87bbb5df46e3f3667ea587bdd00210d55f37080071bdaf1cd72b8032b1`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Parameters of a connected collection of edge directions

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Assume the exact upper lattice with no positive integer horizontal period, in a stationary law as in [FACES.md](FACES.md). The result in that note was over a field containing both lattice phases. Here **omit the upper translation from the constants**. This distinguishes direction groups which can change the relative positions of the two boundaries. We work with the same strip of strictly convex faces, calling the two boundary lines the wall and the top.

## 1. Conclusion

There is an invariant countable real closed field $`F`$ containing the lattice basis, specified below. Work with all unit edge directions outside $`F^2`$. Group them by the face and sixty-degree rule of §4 of the face note. Use the same incidences, i.e. nonzero vector sums on the face. For a connected component $`C`$ of this incidence graph put
```math
 m_C=\operatorname{trdeg}_F F(\text{all directions of }C).
```
For a finite path from the wall to a **site** of the upper lattice at height above $`H`$ but below the horizontal truncation, sum only the oriented steps belonging to the groups of $`C`$. Write $`U_C`$ for this vector and set
```math
 d_C=\operatorname{trdeg}_F F((U_C)_x,(U_C)_y).
```
Then $`d_C`$ is independent of the path and its two endpoints. At least one component has $`d_C>0`$. For every such component
```math
 \boxed{\qquad m_C\ge d_C+1.\qquad} \tag{1}
```
On **each** strictly ascending path as above there are at least $`m_C-d_C+2`$ different directions modulo sixty degrees from this component. Each such component has faces with **at least four nonzero group sums** arbitrarily far left and right. In particular one cannot transmit the two boundary positions using only faces with three such groups, even if other edges on the faces occur in cancelling pairs.

In defining $`U_C`$ one may take paths to any cut endpoints connected to the upper lattice portion by steps of directions in $`F^2`$, assigning zero to shortened steps on the cut. We use the drawing of $`J`$ from the face note. Two chosen high sites can be compared by ascent and the horizontal truncation as in §3.

## 2. Constants and recurrence

We describe the choice of $`F`$ carefully because branch values used later may depend on the whole sample. Use the lattice basis $`M`$ in an invariant convention and a fixed integer $`H`$ as in the face note. Also use the following conditional distributions. For each integer $`R`$ list the sites within horizontal distance $`R`$ of the origin between the wall and $`H+3`$, and enumerate all sums of oriented unit steps from this finite list with each step used at most once. Include just sums of subsets if desired, allowing either orientation. We need sums from simple paths only. Use as observables these vectors, their individual coordinates and unit vectors of all edges, in any fixed measurable order with zeros for missing entries. Take the probability laws of each observable conditional on invariant events. By the ergodic theorem, outside a common null set the empirical distributions along positive and negative integer shifts converge weakly to these conditional laws. Use a countable determining family of continuous functions. There are deterministic bounds on sizes in each window by separation.

Include in $`F`$ all atoms of the scalar laws and coordinates of all atoms of vector laws. For the vector laws in the plane also include the coefficients of normalized equations for every irreducible real polynomial curve having positive mass for the nonatomic part of that law. Here one may normalize by setting the first nonzero coefficient in a fixed order to one. There are countably many such polynomials. Distinct irreducible real polynomials in two variables up to scalars have only finitely many common real zeros, by elimination or the plane curve intersection bound. Thus the positive nonatomic masses add on disjoint sets up to null sets.

For clarity the polynomials can be read measurably from the law. An alternative construction avoids any need to enumerate curves directly. Subtract the atoms, which have measurable enumeration by mass and position. For degree bound $`b`$, evaluate the vector of all real monomials of degree at most $`b`$ on independent points drawn from the normalized remaining law, if nonzero. For each sample size at most the length of that vector, take the orthogonal projection matrix onto the linear span of the sampled vectors. Include the entries of all atoms of these matrix laws in $`F`$. If a polynomial of degree at most $`b`$ vanishes on a set of positive nonatomic mass, condition on that set. Its images span a proper subspace up to null sets. Use the smallest such subspace, for example the range of the conditional second moment matrix. As many independent draws as its dimension have positive probability of spanning it, by successive avoidance of proper subspaces. Thus its projection is one of the atoms, and the law on that set satisfies a nontrivial polynomial relation with the included coefficients. For an irreducible polynomial of degree exactly $`b`$ its coefficient vector even spans the orthogonal complement, by the finite intersection observation. This construction yields all the required coefficients using only countably many matrix laws. Measurable enumeration of finite-mass atoms can for example be done using successively finer rational boxes in a bounded range, keeping nested half-open boxes of mass at least $`1/n`$ and checking their limits, then taking the union over $`n`$.

Take the real algebraic closure in the reals of the field generated by this countable invariant list, $`M`$ and the rationals. Its elements have labels from a fixed countable set of instructions using list indices, rational operations and ordered real roots. The actual enumeration as well as the resulting field is invariant. In particular the following fact holds for the listed observables. On any fixed sample outside a common null set, the frequency of visits to the zero set of **any** nonzero real polynomial in one or two coordinates, at times when these coordinates are algebraically independent over $`F`$, is zero. We justify the qualification about independence next.

For each observable, decompose its conditional law into the atoms, the nonatomic restrictions to the positive-mass irreducible curves, and the remainder. In one dimension just remove the atoms. Delete from the observable sequence all values satisfying any nonzero polynomial relation over $`F`$. The empirical subprobability measures of what remains still converge weakly, now to the corresponding restriction of the conditional law. Indeed the test for retaining a value is measurable, with the same $`F`$ on every shift, so one applies the ergodic theorem again including this test. All atoms and positive-mass curves have been removed. The limit gives mass zero to every proper polynomial zero set by factoring the polynomial. The closed-set bound for weak convergence proves the fact simultaneously for all polynomials, including ones chosen after the sample is given.

Conditional on the invariant data the lattice phase still has the invariance from §3 of the odd degree note [ODD.md](ODD.md). Its transcendence degree over $`F`$ is positive by irrationality in at least one direction. For instance in the one-resonance case a power of the shift fixes one new phase coordinate and acts by an irrational rotation on the other. In the absence of a resonance both coordinates are independent uniform variables conditional on the invariant data.


## 3. Separating components

Apply §§4–5 of the face note, with the unit directions outside $`F^2`$ in place of the variable directions there. Infinite groups are still impossible because their directions would have positive conditional frequency and thus belong to $`F^2`$. Each face has its oriented sum of all steps outside the groups in $`F^2`$. The shortened steps at the top need a small qualification. Along any stretch reaching the top line and returning, all new steps together have sum in $`F^2`$ since the old endpoints of the stretch are upper lattice sites. This suffices for the face sum. Any unit edge that is shortened is in the high lattice. Hence all its angular rates are zero over $`F`$.

The degree tests, absence of finite components and finiteness of the number of components in the face note follow unchanged. For the finite component argument one differentiates over $`F`$ and uses the prescribed zero increments on the top, since the total on the replaced stretch is constant over $`F`$. To see that $`m_C`$ is finite, the field of the coordinates of $`J`$ has finite transcendence degree after adjoining the two upper phases by the finite-patch argument of §5 of the odd degree note. This suffices also before adjoining them.

For any one component $`C`$, its oriented edge sum around every face belongs to $`F^2`$. Indeed either it is zero for each group separately, or the groups contributing nonzero sums are all in that component and the result follows by closure. Thus the edge sum for $`C`$ around any finite circuit belongs to $`F^2`$. Two bottom-to-high paths can be compared by joining their bottom ends on the wall. From their upper ends use ascending high edges to the top, then the line across, with no steps of $`C`$. This proves
```math
 U_C(P)-U_C(P')\in F^2. \tag{2}
```
In particular $`d_C`$ is well defined. Along an ascending path the sum of these vectors over components is the endpoint difference up to a vector in $`F^2`$. The upper lattice translate has positive transcendence degree. Hence at least one component has $`d_C>0`$.

We record a finite uniqueness property for the angular data alone. Take finitely many whole groups of a component, called the interior groups. Fix all the outside groups of that component which share a face of nonzero incidence with any interior group of nonzero incidence. The field $`E`$ can be any real subfield containing $`F`$ and the coordinates of those fixed directions. Then the field obtained by adjoining the interior directions to $`E`$ is finite of **odd degree** over $`E`$.

Indeed a first derivative of the interior directions fixing $`E`$ gives a finite angular variation preserving every face closure. This follows by differentiating the constant sum for $`C`$ on the face. All zero group sums remain zero identically by the sixth roots relation. By §5 of the face note the variation must vanish, which proves algebraicity by the derivation argument. Next take any real embedding over $`E`$ of the resulting finite extension. Replace only the interior group directions by their images. The face closures hold for these exact new steps by the same constant sums, and all steps retain their lengths. Integrate the differences of new and old steps on the drawing. This gives a finitely supported displacement $`v`$ fixing the wall and top, as in §5 there. Extend by zero above the cut. On a contact $`pq`$,
```math
 (q-p)\cdot(-v_q+v_p)=|v_q-v_p|^2/2\ge0.
```
The pinned property applied to $`-v`$ says every displacement vanishes. Hence the embedding is the identity. The nonreal embeddings pair by complex conjugation, proving odd degree. This proof does not require extending the embedding to any of the other components.

## 4. A branch argument for one component

Suppose $`m_C=d_C>0`$ for some component. In applying recurrence with such a component specified we may condition on the invariant event of its existence and mark one such component uniformly among the finitely many choices. This gives a stationary law. Any positive-probability exception among the finitely many choices would persist with positive probability in this law. The empirical assertions in §2 still hold since they already held for the unmarked samples.

At each wall site $`i`$ use the same translation-equivariant choice of a simple ascending path to the upper lattice. Let $`u_i`$ be a maximal algebraically independent subtuple over $`F`$ of its $`U_C`$, choosing the same coordinate indices for all $`i`$. This is possible by (2), which gives
```math
 u_i=u_0+\delta_i,\qquad \delta_i\in F^{d_C}.
```
Write $`u_0=(t,w)`$ where $`w`$ is absent for $`d_C=1`$. Let $`G`$ be the real algebraic closure in the reals of $`F(w)`$ and put $`K=G(t)`$. The first coordinate $`t`$ is transcendental over $`G`$. By the supposition, **all** directions of $`C`$ are algebraic over $`K`$.

Adjoin the finitely many directions of $`C`$ along the chosen path at zero to $`K`$, obtaining $`K_0`$. Its degree is even. Otherwise any specialization of $`t`$ to a number transcendental over $`G`$ would extend to a real embedding by the odd-degree real-root argument. The sum of the corresponding scalar coordinates of the chosen unit steps would then have arbitrarily large absolute value, impossible since the number of terms is fixed. Choose a finite set $`R`$ of possible finite branch values for the normal closure over $`G(\mathrm i)(t)`$, where $`\mathrm i^2=-1`$, as in §3 of the odd degree note.

For each group realize it geometrically by the union of its edges and all closed faces incident to these edges. This is a compact connected set. At each vertical integer cut take **all** groups of $`C`$ whose realization meets that line. Only finitely many meet it. In fact the line segment within the strip meets only finitely many faces by local finiteness of the drawing, and each face has finitely many incident edges. At the cut through zero choose defining polynomials over $`F[u_0]`$ for the coordinates of these directions with nonzero leading coefficients and discriminants at $`u_0`$. This is possible by $`m_C=d_C`$ and separability. Let $`P`$ be the product of these tests, a nonzero polynomial in $`d_C`$ variables, or 1 for an empty list.

The label consisting of the coordinate choices, these polynomials, and the indices of the observable in §2 giving $`u_0`$ can be selected from a countable set by a measurable rule, using the invariant enumeration of $`F`$. Its occurrences have positive frequency in both directions almost surely. At a cut $`i`$ with the same label the branch values of the cut field over $`G(\mathrm i)(t)`$ are among the zeros in $`T`$ of
```math
 P(T+(u_i)_1-t,\ (u_i)_2)
```
with the second argument omitted if absent. For each $`r\in R`$ the substitution $`T=r`$ gives a nonzero complex polynomial in the entries of $`u_i`$, since the first variable is translated by a constant. At least one real or imaginary part is a nonzero real polynomial. Occurrences of the label with this test zero have frequency zero by §2. In that application the observable index is the same at every such occurrence, and its entries there are algebraically independent over $`F`$. We may thus take cuts arbitrarily far left and right with these labels, both avoiding $`R`$.

Adjoin to $`K`$ the directions in the two cuts to obtain $`K_1`$. As in §4 of the odd degree note, disjoint finite branch sets give
```math
 [K_0K_1:K_1]=[K_0:K].
```
Briefly, over the algebraically closed constants $`G(\mathrm i)`$ the two normal closures have intersection unramified except possibly at infinity. Riemann–Hurwitz forces this intersection to be trivial. Linear disjointness descends on removing $`\mathrm i`$ by reality of the fields. On the other hand take as interior groups all those of $`C`$ with realization strictly between the cuts. These are finitely many, and their external neighbours by nonzero incidence are among the two cut lists, by connectedness of each realization. Take the cuts far enough to enclose all the groups used for $`K_0`$. The odd-degree property of §3 with $`E=K_1`$ contradicts the last display. This proves (1).


## 5. Restrictions visible on paths and faces

Take real derivations of the direction field of $`C`$ fixing $`F(U_C)`$. They have dimension $`m_C-d_C`$. Vary the steps of this component by such a derivative and set all other edge increments to zero. The increments integrate by the constant-sum identity in §3 and have zero total change from the wall to the upper line. At every site of $`J`$ above $`H`$ in the strip the integrated velocity is zero by ascent, so the field extends by zero at higher sites. This construction concerns the edge equations only. The derivations need not extend to derivations fixing the directions in other components.

The crosscut argument of §3 of the face note implies injectivity of the map to the angular rates along any one strictly ascending path. Use only its directions in $`C`$ transcendental over $`F(U_C)`$ and group them modulo sixty degrees. Their step sums are nonzero since the steps ascend. The sum of these vectors has coordinates algebraic over $`F(U_C)`$ by the definition of $`U_C`$ and (2). It is nonzero by ascent and injectivity since $`m_C>d_C`$. They span two dimensions since otherwise their algebraic lengths and common line would make them algebraic and hence each direction algebraic. As in that note the two independent closure equations give the path count stated in §1.

For each group let $`\omega_g`$ be its angular rate as a linear functional on all real derivations of the direction field of $`C`$ over $`F`$. Every such functional is nonzero. At a face where the three nonzero sums are $`D_1,D_2,D_3`$, the corresponding functionals satisfy
```math
 D_1\omega_1+D_2\omega_2+D_3\omega_3=0.
```
If the vectors span the plane, the kernel is one-dimensional, so the three functionals are proportional. If they are collinear, their pairwise direction ratios are algebraic constants since each sum is a fixed nonzero algebraic complex multiple of a unit direction and their lengths are algebraic numbers. Then their angular rates coincide. In either case at a face with exactly three incidences the span of the functionals is one-dimensional. If this held at every face of $`C`$, connectedness would make all its angular rates proportional. They have common kernel zero by generation of the field. This contradicts $`m_C\ge2`$.

In fact some face sees two linearly independent angular rates, and hence at least four groups with nonzero sums. Such faces occur arbitrarily far to each side by stationarity, using uniform marking as in §4 and ruling out a first or last abscissa. They also have positive conditional frequency in the sense of counts of chosen face representatives per unit interval, by the same argument as for infinite groups in the face note.

These restrictions do not rule out a recurrent network in which four or more groups meet at some larger faces.
