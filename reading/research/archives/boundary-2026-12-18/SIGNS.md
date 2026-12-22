> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/SIGNS.md) · source SHA-256 `1c3d9abf16a561ca44f36b07a4ed8e1fdb1b6d30442405a6aff61bbb053432a8`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Signed angular variations across the strip

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Use the strip and the field $`F`$ of [CHANNELS.md](CHANNELS.md). Mark a component $`C`$ with $`d_C>0`$. Almost sure statements below apply simultaneously to all such choices by uniform marking. Write $`V`$ for the real space of derivations of its direction field over $`F`$, and $`L:V\to\mathbb R^2`$ for $`D\mapsto DU_C`$. These identifications do not depend on the selected bottom-to-high path by (2) there. The dimension of $`V`$ is $`m_C`$ and $`L`$ has rank $`d_C`$. In particular a nonzero invariant covector $`l`$ is available, choosing the first nonzero coordinate functional of $`L`$.

Here are three restrictions on each such component.

* Some face has its **oriented unit steps of $`C`$ outside every closed semicircle**, in the sense that no closed semicircle contains them all. In particular there are three strictly enclosing directions or two nonparallel opposite pairs, and their occurrence is simultaneous on one face. The assertion is about individual steps, including those in groups with zero net sum on that face.
* At every face seeing two independent angular rate functionals, some signed variation from $`V`$ has **strictly negative signed area**. Such faces occur by §5 of the component note.
* Either some face admits a variation of **strictly positive signed area**, or there is a nonzero variation giving area zero on every face. In the latter alternative, if no positive area is possible, some face must have at least four nonzero increments in this variation, outside any closed semicircle of original directions. With exactly four, all four angular rate functionals at the face are proportional on $`V`$ if these are all its steps of $`C`$.

Existence of a face in these conclusions implies that such faces occur arbitrarily far both ways by stationarity. The statements use the actual signed variations. Multiplying a variation by $`-1`$ preserves its signed area.

## 1. Parallel variations

For $`D\in V`$ use the increments $`\omega_g(D)d_e`$ on an oriented edge of group $`g`$ of $`C`$, with old step $`d_e`$. Use zero elsewhere. Here $`\omega_g`$ is the angular rate used in §5 of the component note. This is a negative quarter turn of the change in direction. These increments close on every face, irrespective of the signs of the rates. Integrate them to obtain a map $`P(D)`$ zero on the wall. Its value along the top line is the negative quarter turn of $`L(D)`$. Each face with counterclockwise vertices $`p_1,\ldots,p_n`$ contributes a quadratic form
```math
 A_f(D)=\tfrac12\sum_j\det(P_{p_j}(D),P_{p_{j+1}}(D)),
 \qquad p_{n+1}=p_1 .
```
For a simple strictly ascending path $`Q`$ from the wall to the top line set
```math
 B_Q(D)=\tfrac12\sum_{pq\text{ along }Q}\det(P_p(D),P_q(D)).
```
For any two disjoint such paths ordered from left to right,
```math
 B_{Q'}-B_Q=\sum_{f\text{ between }Q,Q'}A_f .\tag{1}
```
This follows by ordinary cancellation, since both boundary lines are mapped to points. The integrated map uses the same normalization after a horizontal shift. No estimates on its size are needed.

## 2. Stationary comparison

Suppose the forms $`A_f`$ are all positive semidefinite or all negative semidefinite. Then
```math
 \bigcap_f \ker A_f\ne\{0\}. \tag{2}
```
Work on the invariant event of either alternative with zero intersection, changing all signs to make them positive semidefinite. At each wall site choose an ascending path by a measurable equivariant rule. Select those contained in a horizontal window of radius $`R`$ about their start, where $`R`$ is a fixed integer. In one residue class modulo $`2R+2`$ these selected paths are disjoint. One can condition on selection at zero and use the induced return map of the shift by $`2R+2`$ on this event. It preserves the conditional probability by partitioning according to the first return time and using recurrence in both directions. Such conditioning suffices since the events at zero exhaust the law as $`R`$ increases.

Along these successive returns the forms $`B_Q`$ increase in the positive semidefinite order. They are stationary under the natural identifications of fields and derivations. Concretely, the directions do not change on rerooting and the sums $`U_C`$ differ only by vectors in $`F^2`$. All data are measurable by enumerating the countable fields and taking a transcendence basis in the order of the sites in increasing windows, using simple-root differentiation at algebraic extensions. Changing the basis only effects a simultaneous change of coordinates on the forms and covectors. If the common kernel is zero, finitely many faces witness it. Thus for some two selected paths the difference is positive definite, since the paths tend to either infinity and eventually enclose all these faces.

For precision, the argument with inertia from §5 of [PRESSURE.md](PRESSURE.md) now applies. The numbers of positive and negative eigenvalues are monotone in opposite directions and stationary, hence constant almost surely. A positive definite increase somewhere implies zero nullity everywhere. For two such forms $`P\le Q`$ their segment is nonsingular by constant inertia. Differentiating the inverse along the segment gives
```math
 P^{-1}(l,l)\ge Q^{-1}(l,l)
```
with strict inequality for a positive definite difference because $`l\ne0`$. This stationary monotone real sequence must be constant, a contradiction. This proves (2).

Any nonzero $`D`$ has a noncollinear image of some face. Indeed a nonzero increment in a collinear face must be accompanied by an increment on the opposite parallel edge. Strict convexity permits just this one partner, regardless of signs. Following the partners across consecutive faces strictly increases the coordinate normal to their common direction into the initial face. This contradicts finiteness of the group as in §3 of [PARALLEL.md](PARALLEL.md).

## 3. A local sign

Here are two useful statements for signed parallel polygons. Directions are taken in strict cyclic order as on one of our faces, and a scalar of either sign or zero can multiply each original step.

If the original directions available for nonzero steps lie in a closed semicircle, the signed area is nonpositive. Equality implies a collinear image. Rotate coordinates so the directions have nonnegative vertical components and order them starting at the positive horizontal. On the nonhorizontal steps let the original abscissa per unit height be $`s_1>\cdots>s_k`$. Let $`Y_j`$ be the cumulative **signed** height after step $`j`$, so $`Y_0=Y_k=0`$. Horizontal steps are at height zero in this placement. Integrating $`-y\,dx`$ gives
```math
 A=-\tfrac12\sum_{j=1}^k s_j(Y_j^2-Y_{j-1}^2)
   =-\tfrac12\sum_{j<k}(s_j-s_{j+1})Y_j^2 .\tag{3}
```
The empty case is immediate. In the equality case every nonhorizontal increment vanishes.

In particular if the semicircle hypothesis held at every face for the steps of $`C`$, (2) and the noncollinearity assertion would contradict (3). Directions outside every closed semicircle contain zero in the interior of their convex hull. For the stated simpler witnesses, triangulate that cyclic polygon. Either a triangle strictly surrounds zero or zero is on an interior diagonal. In the latter case take the two triangles sharing that diagonal. If the two opposite vertices are not antipodes, they and one endpoint of the diagonal form a strictly enclosing triangle. This follows by taking the intersection of their segment with the diagonal and choosing the endpoint on the other side of zero.

For the second sign test, let $`c_j`$ denote the signed length multiplying a unit direction. For any list of distinct cyclic directions, signed area is **strictly negative** on all nonzero closed lists satisfying $`\sum_j c_j=0`$. Here is a proof which also allows angles exceeding a semicircle between some of the directions. Set $`n(t)=(\cos t,\sin t)`$ and take the normals of the directions by a clockwise quarter turn. On each interval between successive normal angles set $`h(t)=n(t)\cdot P_j`$ where $`P_j`$ is the vertex after the first of the two steps. The function is periodic and continuous because each step is orthogonal to its normal. Its derivative has jump $`c_j`$ at the corresponding normal. Consequently
```math
 \int h=\sum_j c_j,\qquad
 2A=\sum_j c_j h(t_j)=\int (h^2-(h')^2),
```
using the determinant formula and integration by parts between jumps, with all integrals over one period. When the mean vanishes, the last integral is nonpositive by the periodic Wirtinger inequality, or by the Fourier series. Equality requires a first harmonic, so all jumps vanish. The image of $`V`$ on the list of increments has dimension at least two whenever there are two independent angular rate functionals. Hence the signed sum of lengths can be made zero there with a nonzero list.

## 4. The possible null variation

If no positive signed area occurs, all forms are negative semidefinite. By (2) there is a nonzero $`D`$ in their common kernel. Take a face with a noncollinear image. By (3) the original directions of its nonzero steps are outside every closed semicircle. Three noncollinear steps closing up would give a triangle of nonzero area. Thus at least four steps are used.

If there are just four available directions of $`C`$ there, the space of scalar multiples closing up is two-dimensional. In this space one drawing has positive area. Indeed zero is in the strict interior of the convex hull of the four unit directions, so there are strictly positive multipliers summing the directions to zero. The positive area assertion for this polygon follows as in §2 of the parallel note. Therefore the image of $`V`$ there is at most one-dimensional, since by assumption it cannot realize that positive area. This gives the last assertion in the list of restrictions.

In particular if each face with directions of $`C`$ outside every closed semicircle has at most four of them, and each such face of four has two independent angular rate functionals, **both signs of area occur** somewhere in the component. We have not excluded the occurrence of both signs. The comparison is conditional on the stationary exact upper lattice, as in the component note.
