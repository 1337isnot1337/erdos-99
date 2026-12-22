> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/SIDE.md) · source SHA-256 `a3990b700076829b9d87a72ee4e4e402b36e83b8f5d8f2628f06356b025528b5`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# One-sided wall support and intersections of contact paths

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Use a typical stationary limit as in [EXIT.md](EXIT.md) and suppose the limiting lattice has no positive integer horizontal period. We always work with the highest full horizontal unit row as the wall. By a loading here we mean a nonzero nonnegative equilibrium off that wall, with positive finite total reaction and the uniform straight cut bound of [FAN.md](FAN.md). No probability law for the choice of loading is required.

## 1. Conclusion

If a loading has wall support bounded on **either one side**, that loading has only the middle direction in its limiting fan of forces. If its wall sites are bounded below in abscissa, no loading in the packing can have a positive coefficient at the greatest slope. If bounded above, no loading can have one at the least slope. In particular if some loading uses both extreme directions, every loading has wall support unbounded on both sides.

A more general exclusion used below concerns paths. An upward contact path will be called asymptotically aligned in direction $`d`$ here if it has unit steps tending to $`d`$ and, writing $`p_n`$ for successive vertices,
```math
 d\cdot p_n=n+\gamma+\tau_n,\qquad
 \gamma\in d\cdot\mathcal L,\quad \tau_n\to0.
```
Necessarily $`\tau_n\ge0`$ and $`\tau_n`$ is nonincreasing by the unit lengths. Such paths are furnished in every positive direction by the exit theorem. If a loading exists and two directions of such paths occur, **neither direction can have even one exact lattice ray**. Moreover the path of lesser slope cannot have concave abscissa as a function of height eventually, nor the path of greater slope convex abscissa eventually.

## 2. The intersection argument

Let $`d`$ have smaller slope, $`f`$ larger. Suppose a unit path in direction $`d`$ has concave abscissa eventually. The argument of §3 of [ROOF.md](ROOF.md) applies to this path alone. It uses monotone slopes, boundedness of the slopes at large heights and density-one lattice agreement along a path. With $`b=(d_y,-d_x)`$ it supplies actual lattice sites $`q_n`$ and
```math
 p_n-q_n=\xi_n b+\tau_n d,\qquad
 \xi_n\le0,\qquad 0\le\tau_n\le o(1)|\xi_n|,\qquad
 \xi_n\to0 .
```
In particular $`\xi_n`$ is nondecreasing to zero. We can retain a portion on which the error norm is less than $`1/20`$ and the $`o(1)`$ factor is at most $`1/10`$.

The occurrence of the path in direction $`f`$ supplies paths starting in translates of a common bounded box arbitrarily far to the left. For this step it suffices to repeat a weaker property: all steps have slope within less than a quarter of the difference of limiting slopes from that of $`f`$, with vertical component at least $`f_y/2`$, and at every vertex the projection on $`f`$ has form
```math
 n+\gamma'+\tau'_n,\qquad \gamma'\in f\cdot\mathcal L,\qquad
 0\le\tau'_n\le1/20 .
```
The first path has a tail with these bounds. This event is measurable by testing finite paths with these bounds, using finite branching and the discrete choices of the initial projected value. The latter are spaced by $`1/2`$ since $`f`$ is a triangular lattice unit direction. Recurrence under integer shifts, including the corresponding shift of the lattice, now gives the assertion. We may also require $`\tau'_n\to0`$ on the repeated paths: for example the uniform bound above together with the slope bound gives $`\sum(1-f\cdot(p'_{j+1}-p'_j))<\infty`$, so the steps tend to $`f`$. Density-one lattice agreement on the path forces the limit of $`\tau'_n`$ to be zero.

Each such path from sufficiently far to the left intersects the portion of the first path, at heights tending to infinity. This follows by comparing abscissas as functions of height, since all slopes of the repeated paths exceed those of the first tail by a positive constant. By planarity the meeting contains a common vertex $`p_n`$. In the $`f`$ projection the two labels at that vertex differ by a multiple of $`1/2`$. The sum of the error bounds is less than $`1/2`$, so that
```math
 0\le \tau'_j=f\cdot(p_n-q_n)
       =(f\cdot b)\xi_n+(f\cdot d)\tau_n .
```
Since $`f\cdot b=a=\sqrt3/2`$ and $`|f\cdot d|=1/2`$, this is possible only if $`\xi_n=\tau_n=0`$. The first chain has reached its transverse limit and therefore continues on the exact lattice ray. At the common vertex $`\tau'_j=0`$ also, so all future steps of the other chain have $`f`$ projection one and must equal $`f`$. They too are on the lattice. The case where the higher slope path is convex follows by reflection. An exact lattice ray in either of the two directions satisfies the corresponding curvature condition. Two exact lattice rays contradict [CANOPY.md](CANOPY.md) in the presence of a loading, proving the path assertions.

## 3. A one-sided system

Suppose the loaded sites of a particular system are bounded to the left, i.e. have $`x\ge B`$ for a finite $`B`$. Write $`s`$ for the least slope with a positive fan coefficient. Every positive edge is in
```math
 x-sy\ge B .
```
Indeed for the normal proportional to $`(-1,s)`$ and a level strictly beyond the wall supports, both terms on the right of (3) of the fan note vanish. Test levels avoiding vertices. Any positive edge in the forbidden region would have to be parallel to $`(s,1)`$, and would continue down this same line by equilibrium to a loaded wall site there, impossible.

At every height the leftmost abscissa of the positive graph is finite and attained. There is an ascending path from a loaded site to infinite height and there are locally only finitely many edges. In every bounded height slab a finite abscissa bound on the right suffices for the study of this leftmost function: use the abscissas of the ascending path on that slab. The same clipped maximum argument as in the roof note shows that the leftmost abscissa is concave. In detail a strict minimum of $`x`$ minus the chord interpolation of the two extreme values at two heights is attained in a compact part of the slab by the displayed lower bound. It propagates to every neighbour by equilibrium, unless it reaches the bounding levels where it is impossible. A finite closed positive component is impossible by equilibrium tested against position. Thus the left graph follows an upward unit path with nonincreasing slopes. Its slope limit is at least $`s`$ by the lower bound and is finite. It is at most $`s`$ by the positive mass along that direction in the fan limit, which would be outside the support for a strictly higher limiting slope. Hence the path has limiting slope $`s`$.

By §§1–2 no other loading can have a positive fan coefficient at a higher slope. Apply this to the chosen loading itself. Its limiting fan is a single direction. The ratio of the horizontal to the vertical wall reaction must lie in $`[-1/\sqrt3,1/\sqrt3]`$ because every contact from the wall has vertical component at least $`a`$. Thus the single direction is the middle one. The other two slopes lie strictly outside that closed interval as the lattice has no horizontal unit direction. For any other loading its list of positive directions can therefore contain at most the middle and the lowest slopes.

Reflect the argument for an upper bound on wall abscissas. The proof leaves open a single middle direction with one-sided wall support, and possibly a different loading in the same packing using the middle direction and the extreme on the other side. The case of wall support bounded on both sides was excluded entirely by the roof note.
