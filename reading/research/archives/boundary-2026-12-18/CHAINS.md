> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/CHAINS.md) · source SHA-256 `68bf5b9efcf81c7aaab568e35df0482cac4f6245b4942b48f79954e01503e709`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Horizontal paths give ordered layers

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

We use the flat limit $`S`$ of [SATURATION.md](SATURATION.md). Heights are inward, the wall is at zero, and $`a=\sqrt3/2`$. These layers can have nonconstant heights and spacings. We use the horizontal unit translation graph of [BRAID.md](BRAID.md).

## 1. Statement

Choose any permutation of the extended packing as in (1) of the path note for $`v=(1,0)`$. Its restriction to $`S`$ decomposes $`S`$ into paths $`L_0,L_1,\ldots`$, in order of increasing height, the wall being $`L_0`$. Each is the graph of a piecewise linear function $`f_j`$ on the entire line. If $`h,t`$ are horizontal and vertical steps along any one path, then
```math
 1/2<h<2,\quad |t|<1,\quad h^2+t^2\ge1,\quad (1-h)^2+t^2<1.
 \tag{1}
```
Write $`g(t)=\sqrt{1-t^2}`$. For sites $`p\in L_i`$, $`q\in L_j`$ with $`i<j`$ one has
```math
 |p_x-q_x|<1\quad\Longrightarrow\quad
 q_y\ge p_y+g(p_x-q_x). \tag{2}
```
The vertical order is for **the actual sites**, even if their horizontal coordinates differ. There are absolute constants $`c,C>0`$ such that
```math
 cj-C\le f_j(x)\le Cj\qquad(x\in\mathbb R). \tag{3}
```

Every non-wall site touching the wall belongs to $`L_1`$. Suppose each wall vertex has a contact above it, as is the case for the limiting polygon. Between consecutive such tangent sites there is **at most one** additional site of $`L_1`$. If the consecutive tangents are at horizontal distance two, there is exactly one. In particular every height on $`L_1`$ lies in $`[a,2)`$.

## 2. Orders

Equation (1) is immediate from the graph definition. Each step has absolute slope less than $`\sqrt3`$ since its direction differs from the horizontal by less than $`\pi/3`$. The horizontal advance exceeds $`1/2`$ for both forward steps and reversed steps in their own direction, so each path crosses the entire line. The paths are disjoint by planarity and the permutation condition. Every site on or below the wall has a forced horizontal unit step. The paths above are strictly ordered at each abscissa with the same order for all abscissas. Only finitely many meet a bounded vertical segment by (1) and separation. There are infinitely many, since a finite number would give an upper height bound at each fixed abscissa, and their slope bounds would then contradict the covering of the full plane by the open unit disks about all sites.

For (2), consider a point $`q`$ strictly above the graph of $`L_i`$ and a site $`p`$ of $`L_i`$ within horizontal distance less than one. Take $`p=(0,0)`$, $`q=(x,y)`$, $`0<x<1`$ by reflection, as the assertion for equal abscissas is immediate. Assume $`y\le0`$. Write the next vertex on the right as $`(h,t)`$.

If $`x\le h`$, the graph condition gives $`t<y\le0`$. Unit separation twice gives
```math
 h\ge g(y)+g(y-t)\ge 1+g(t),
```
where the second inequality follows by concavity on $`[t,0]`$. This contradicts (1). If $`x>h`$, then $`0<x-h<1/2`$. When $`y<t`$, separation gives $`t-y>a`$, contrary to the slope bound on the graph up to $`x`$ and its position below $`q`$. When $`t\le y\le0`$ the point $`q`$ is at most as far from $`(h,t)`$ as $`(1,0)`$ is, contradicting (1). Thus $`y>0`$ as required.

For the lower bound of (3), each path up to $`L_j`$ has a site within horizontal distance one of $`x`$ at height in $`[0,f_j(x)+1]`$. The elementary area bound using disjoint disks of radius $`1/2`$ gives the claim. For the upper bound put $`M=1+\sqrt3`$. Each point $`(x,y)`$ with $`y>0`$ is within distance less than one of some site, so $`|y-f_i(x)|<M`$ for some $`i`$ by the slope estimate. Thus $`f_{i+1}(x)-f_i(x)\le 2M`$ for all $`i`$, proving (3).

## 3. Tangencies

A non-wall site $`z`$ having no strictly lower non-wall site at horizontal distance less than one must be on $`L_1`$. For if it were above $`L_1`$, take the edge on that path below it spanning its abscissa. If the abscissa is at an endpoint, this directly gives a lower site. Otherwise one endpoint must be lower than $`z`$. If neither is horizontally within one while lower, then exactly one is lower, at horizontal distance at least one. Let the other endpoint have height $`t`$ above $`z`$. The edge has absolute height change $`t'>t\ge0`$, and horizontal span at least $`1+g(t)\ge 1+g(t')`$, impossible by (1).

Every tangent to the wall has this property. Indeed the bottom height obstacle for all non-wall sites is $`G(x)=g(\operatorname{dist}(x,\mathbb Z))`$ for the wall $`\mathbb Z\times\{0\}`$. It has period one and Lipschitz constant $`1/\sqrt3`$. At a tangent there is equality in the obstacle bound. A lower site at horizontal distance $`b\in(0,1)`$ would have height difference at most $`(1-b)/\sqrt3`$ by periodicity, contradicting separation. Equal abscissas are impossible by the obstacle itself.

Two distinct tangent sites are at horizontal distance at least one, by the same argument. Consecutive tangent sites $`A,B`$ with $`A_x<B_x`$ have
```math
 \ell=B_x-A_x\le2,\qquad |A_y-B_y|\le(2-\ell)/\sqrt3. \tag{4}
```
Indeed the two sets of touched wall vertices occur in order, by their horizontal half-unit ranges. The last vertex of the first set and the first of the second differ in index by at most one, since every vertex has a tangent and the chosen tangents are consecutive. This gives the span bound. The other inequality is periodicity and the Lipschitz bound again.

## 4. The one-extra-site bound

By (1) there are at most three steps of $`L_1`$ from $`A`$ to $`B`$. Suppose there are three, with horizontal spans $`x_1,x_2,x_3`$. All are in $`(1/2,1)`$ since their sum is at most two. The height changes are nonzero. The first step rises and the last descends, by the lower-neighbour property of the two tangents. Reflect the picture horizontally and reverse the traversal if needed to make the middle step rise.

Put $`\rho=2-\ell`$, $`w=x_3-1/2`$ and $`z=w+\rho`$. Thus $`0<z<1/2`$ and $`x_1+x_2=3/2-z`$. The two rises have sum at least
```math
 g(x_1)+g(x_2)\ge a+g(1-z)\ge a+z
```
by concavity with $`x_i\ge1/2`$. The descent has magnitude strictly less than $`g(1-x_3)\le a+w/\sqrt3`$ by (1) and the tangent-line bound. Hence $`B_y-A_y>\rho/\sqrt3`$, contrary to (4). This proves the bound. At span two a single step is impossible, so there is one extra site. The height bound follows from (1), since tangents are at height at most one.

In particular the two-step case through a site $`U`$ imposes both $`|U-A-(1,0)|<1`$ and $`|U-B+(1,0)|<1`$. These conditions do not require $`U`$ to belong to the open disk about the intermediate equilateral tip. Nor have we shown that the two-step case occurs at just one jump in every interval between occupied tips.
