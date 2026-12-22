> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/PARALLEL.md) · source SHA-256 `807e166344b02f187eb318848a21aaae6d159f3e0578dfa7fa6dfbd214962bc7`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Parallel drawings in a stationary strip of convex faces

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Use the graph truncated between two lines from §4 of [FACES.md](FACES.md). The proof works more generally as specified at the end. It uses the actual direction of each edge and a signed-area sum. We may use the larger set of directions outside the atomic list of §2 there, including some algebraic over the lattice. Exclude also the horizontal and upper lattice directions, along with the artificial edges. Call all remaining edges eligible. In particular all variable edges of that note are eligible.

## 1. Result

To each undirected edge $`e`$ assign $`c_e\ge0`$, zero except on eligible edges. Suppose for every face $`f`$
```math
 \sum_{e\text{ on }f} c_e d_e=0 \tag{1}
```
where the steps $`d_e`$ are taken in counterclockwise order. **Almost surely the only assignment is zero.** There is no boundedness or stationarity condition on the assignment. In fact every sufficiently long interval selected from an unbounded sequence of pairs of cuts gives a finite test for this assertion as in §4.

The interpretation is that one draws the same graph with steps parallel to the old ones, allowing edges to collapse but not to reverse, with the two lines each collapsed to a point. The graph need not be injectively drawn. The obstruction also applies to the angular rates of change of the edges in an infinitesimal motion if all those rates have the same sign and the other edges have zero rate. Such rates satisfy (1) after a quarter turn of the linearized closure equations.

## 2. Integration and area

Integrate the new steps on the graph to get a map $`P`$ on the vertices. This is well-defined because the graph is connected and its bounded faces generate all finite circuits, as in the face note. Normalize $`P=0`$ on the wall. Its value on the top line is constant, say $`(b,h')`$. Every nonhorizontal old edge lies on a strictly ascending path between the boundary lines, by the ascending and descending properties. Every eligible edge is nonhorizontal. Thus $`h'>0`$ if any coefficient is positive. Normalize the coefficients so that $`h'=1`$. On every ascending edge
```math
 0\le c_e (d_e)_y\le1,\qquad 0\le P_y\le1 , \tag{2}
```
using the upward orientation there. Every vertex lies on an ascending path. The horizontal change along a path of maximum absolute slope $`L`$ (abscissa per unit height) has absolute value at most $`L`$, even on any subpath.

Let $`A_f`$ be the signed area of the new boundary of $`f`$, calculated by summing half the determinants of consecutive new positions. It is independent of the initial point and is always nonnegative. Indeed the nonzero steps retain their cyclically increasing directions. For any one of these steps the cross products with the subsequent steps in cyclic order are first nonnegative and then nonpositive. Their sum is zero by closure, so every vertex is to the left of the test edge or on its line. This proves the area assertion by triangulating from the mean of the vertices. Moreover $`A_f>0`$ unless all nonzero steps are collinear. In the collinear case with any positive coefficients, there are precisely two positive steps of equal magnitude and opposite directions, since the original face is strictly convex.

Take two disjoint ascending paths of slope bound $`L`$, with the parts of the boundary lines joining their ends. They bound a finite region tiled by the intervening faces. By cancellation of opposite occurrences of every internal step,
```math
 0\le\sum_{f\text{ inside}} A_f\le 2L . \tag{3}
```
The sum is the signed area of the new outer circuit. The two horizontal portions contribute no steps, and on either side the new path lies in $`|P_x|\le L`$ with height increasing weakly from 0 to 1. Integrate $`P_x\,dP_y`$ on it. No bound on the number of sides or original area enters (3).

## 3. A positive area cost at a chosen path

Every group formed by the rule of §4 of the face note on **eligible** edges is finite by exactly its proof, since no eligible direction is atomic. Let $`Q`$ be any fixed strictly ascending path through the strip. Let $`F_Q`$ be all faces incident to any edge in a group met by $`Q`$. This is a finite list.

On $`Q`$ and the boundaries of $`F_Q`$ impose the individual bounds (2), zero coefficients on ineligible edges, (1) just for $`F_Q`$, and vertical sum one on $`Q`$. This is a compact feasibility problem. Use the individual upper bound $`1/|(d_e)_y|`$ on eligible edges. If the feasible set is empty we have already excluded the normalized drawing. Otherwise
```math
 \min \sum_{f\in F_Q} A_f >0. \tag{4}
```
Indeed for zero area take an edge of $`Q`$ with positive coefficient. At either incident face the only other positive edge is its oppositely directed parallel partner. Follow it to the next face, continuing across the partner there and so on. Every such edge is in the same group, and both its faces are in the list. But this walk must leave any finite group. The parallel edges encountered have strictly increasing coordinate in the common perpendicular direction pointing into the first face. At every step the next edge supports the opposite side of a strict convex polygon. This proves (4).

The test is measurable as a function of a marked path. One can enumerate finite face lists and certify group membership and closure by inspecting incident faces. The minimum in (4) is a finite-dimensional compact minimization of a polynomial expression with fixed finite input. For instance for fixed combinatorial data its comparison with a rational threshold is semialgebraic. For an empty feasible set put the cost equal to one, and cap all costs at one.

## 4. Recurrence, and a finite obstruction

Choose a strictly ascending path from the wall site at the origin, using a translation-equivariant order relative to the starting site. It has finite length and some finite slope bound $`L`$, its list $`F_Q`$ fits in some bounded horizontal interval about the initial site, and its capped cost is positive. Use the countable cover of samples by events where these data are bounded by integers $`L,R`$ and below by $`1/N`$ for positive integers $`N`$. The event containing any given typical sample recurs under translations arbitrarily far in either direction. On that sample choose as many paths as desired in disjoint translates of the corresponding boxes. Choose them ordered from left to right with at least one unit of horizontal gap between boxes.

Take the two extreme paths and more than $`2L N`$ intermediate ones. All the lists for intermediate paths lie inside the two extreme paths, and are disjoint. If (1) held on the graph with the normalization above, (4) on the intermediate paths would contradict (3). In fact it already suffices to impose (1) on the faces between the two extreme paths, zero on ineligible edges there, and the normalization of the vertical change on one of the paths. The normalization then holds on every one by closure, and the estimates for the two extreme paths use only their own ascent. To ensure the individual bounds needed by the intermediate lists, choose for each edge of $`F_Q`$ an ascending path containing it when nonhorizontal. Enlarge the box radius $`R`$ of the event by the maximum of the horizontal excursions of this finite list of paths, taking a further countable cover. Now use (4) unchanged. All these additional paths for an intermediate box lie inside the two extreme paths and give (2) by closure. This proves the claimed finite test.

## 5. Consequences

First use the incidence graph of the face note. In **each** of its components there is a face with a nonzero total vector of the variable edges on that face. Indeed if one component had total zero on each incident face, put coefficient one on all its groups and zero elsewhere. At every face the groups which are present but not incident in the graph have individual sum zero. Every group with nonzero sum there is in the same component. Thus (1) holds, a contradiction. In particular each component repeatedly meets edges of algebraic direction whose vector sum on the face is nonzero. To see repetition, the finitely many components from §5 of the face note are translation equivariant as a family. A first or last such face for any component would yield a finite equivariant extremal abscissa among that kind of component, impossible by stationarity.

One may form a second incidence graph on the larger set of eligible directions with the same grouping and nonzero-sum tests. Its components also have to meet faces with a nonzero vector sum of the **ineligible** edges. Here even finite components can be treated by (1). For instance a list of faces in which every edge belongs to an eligible group or the ineligible edges always occur in cancelling pairs cannot be the entire set of incident faces of a component. In this larger graph the proof of face degree at least three in the face note need not apply, since the atom list need not contain every direction algebraic over it.

For any derivation over the field generated by the invariant list of directions and the lattice basis, the angular rates vanish on ineligible unit edges. When the derivation acts by a translation on the upper anchors one assigns zero rates also on the shortened edges and top line, as the full steps between high sites are fixed. Differentiating the face closures, or just using the common top velocity for the new vertices, gives (1) without the sign condition. Consequently the nonzero angular rates of any nontrivial such variation must have **both signs**. The same applies to arbitrary signed solutions of (1). This assertion does not supply a one-sign variation in general.

The area proof only needed a stationary strip tiling by strictly convex faces, two horizontal boundaries, ascent and descent through each nonhorizontal edge, and finiteness of the eligible groups. The pinned algebraic setting supplies one application. It is not known here that arbitrary optimal packing limits admit the required exact top.
