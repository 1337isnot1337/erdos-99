> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/ANGULAR.md) · source SHA-256 `bbeb1f7e12d93d283944de3d9be8e648aa8f5140e05ed36abc89e3e935581844`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# How much can a sum over individual triangles prove?

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This is an obstruction to a class of proofs. It does not give an upper bound on the possible true area loss.

## The estimate

Write $`a=\sqrt3/2`$. Call a triangle admissible if all side lengths are at least 1 and the circumradius is at most 1. Consider a real function $`F`$ of directed edge vectors, odd under reversal. Assume its restriction $`f(\theta)=F((\cos\theta,\sin\theta))`$ is continuous. Suppose for every counterclockwise admissible triangle
```math
 \sum_{v\in\partial T} F(v)\le C\big(|T|-a/2\big), \tag{1}
```
where $`|T|`$ denotes area and $`C\ge0`$. Rotating a triangle through $`\pi`$ gives the same inequality for the negative of the sum. Write $`f_1`$ for the first Fourier harmonic of $`f`$.

**Theorem.** With the stated hypotheses,
```math
 \|f-f_1\|_\infty \le 0.3148522\,C < C/3 \quad (C>0). \tag{2}
```
The weak bound also holds at $`C=0`$. No condition couples the choices of the functions on different radii, and the Fourier coefficients may have either sign.

For example, this covers a normalized mixture of any number of angular harmonics $`6j-1`$ and $`6j+1`$, $`j\ge1`$, with boundary value 1 in the tangential direction, when the mixture is estimated by (1) at each frozen spatial weight. It forces $`C>3`$. In the unit-sided polygon argument of https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/ring-mixture.md the input needed to bound the number of points by the disk area term plus $`0.082`$ times perimeter is an area loss of $`(1/2-0.082)a>0.361`$ per unit side. The direct application of (1) with zero first harmonic, even allowing the harmonics to cancel before estimating each triangle, supplies at most $`0.3148522`$ per side by this normalization. A different argument could extract more from the same geometry. The comparison value $`0.082`$ is reported in https://github.com/factory-ahmet-demirbas/erdos99-reduction/blob/6ac62e9246e8433fd5cec887b956282201c992be/writeup/waves-4-to-9.md and is not a premise of (2).

## A family of pentagons

Subtract the linear functional giving $`f_1`$ on unit vectors. Its triangle sum is zero. Rotate to test the value at any chosen direction and take the even part by reflection in that axis. Reflection reverses orientation, so use the absolute bound from (1). Denote this even restriction with the first harmonic removed again by $`f`$. We only need $`|f(0)|`$. By oddness under a half-turn, the even frequencies vanish. Equality on equilateral triangles kills all frequencies divisible by three. Thus the only remaining frequencies are
```math
 \mathcal N=\{6j-1,6j+1:j\ge1\}.
```
Use coefficients $`c_n`$ of $`\cos(n\theta)`$.

For $`0\le d\le\arccos(81/100)`$ put
```math
 u=\cos d,\quad x=\arccos(1/2-u),\quad
 \alpha=(x-d)/2,\quad \beta=(x+d)/2,\quad r=2\cos\alpha.
```
Then $`4\cos\alpha\cos\beta=1`$, and $`0\le d<\pi/5`$ gives $`\pi/5<\alpha\le\pi/3`$, $`\pi/3\le\beta<2\pi/5`$. Indeed $`x`$ decreases with $`d`$, its derivative has magnitude $`\sin d/\sin x<1`$, and $`d=\pi/5`$ gives $`x=3\pi/5`$.

Replace a unit segment by four unit steps in directions $`x,d,-d,-x`$ relative to it. They have the same total displacement. The resulting pentagon splits into a central triangle $`(1,r,r)`$ and two triangles $`(1,1,r)`$. All are admissible. Their circumradii are $`r^2/\sqrt{4r^2-1}`$ and $`1/(2\sin\alpha)`$ respectively, with $`1\le r\le 2\cos(\pi/5)`$. Even the shared diagonals obey the Delaunay condition since their opposite angles sum to $`\pi-2\alpha+\beta\le\pi`$. This extends the test with two isosceles triangles used for a single harmonic in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/ring-bound.md.

Summing (1) cancels the two internal edges. For every rotation $`t`$,
```math
 \begin{aligned}
 M_df(t)&=f(t)-f(t+d)-f(t-d)-f(t+x)-f(t-x),\\
 |M_df(t)|&\le C E(d),\\
 E(d)&=(u+1/2)\sin x+u\sin d-3\sqrt3/4\le d.
 \end{aligned} \tag{3}
```
For the area formula, the two side triangles have total area $`\sin(2\alpha)`$ and the middle one has area $`\cos\alpha\sin\beta`$. For the upper bound, $`(u+1/2)\sqrt{1-(1/2-u)^2}`$ is increasing on $`[0.81,1]`$, by the sign of $`1+u-2u^2`$. The multiplier of $`M_d`$ at frequency $`n`$ is
```math
 m_n(d)=1-2\cos(nd)-2\cos(nx).
```

## High frequencies

For each dyadic integer $`p=1,2,4,\dots`$ use the block $`B_p`$ of $`n=6j\pm1`$ with $`p\le j<2p`$. Set $`d_p=2\arcsin(1/(6p))`$, so $`\cos d_p=1-1/(18p^2)`$ and $`d_p\le17/(50p)`$ by $`\arcsin t\le t/\sqrt{1-t^2}`$. For $`p\ge1024`$, $`m_n(d_p)\ge2`$ on $`B_p`$. To see this, $`1.99\le nd_p\le4.08`$ so $`\cos(nd_p)\le-1/4`$. Also $`|x-2\pi/3|\le 1/(9p^2)`$ by the derivative of arccosine. Hence $`\cos(nx)\le-1/2+12/(9p)`$ since $`n\equiv\pm1\pmod6`$. For the smaller $`p`$ positivity is checked below.

Bessel's inequality applied to (3) gives
```math
 \sum_{n\in B_p}m_n(d_p)^2 c_n^2\le 2C^2 E(d_p)^2.
```
In particular $`\sum_{n\in B_p}|c_n|\le17C/(50\sqrt p)`$ for $`p\ge1024`$. Thus the Fourier series is absolutely convergent and represents the continuous function everywhere. More generally, for any real weights $`b_n`$,
```math
 \left|\sum_{n\in B_p} b_n c_n\right|
 \le \frac{17C}{50p}\left(2\sum_{n\in B_p}\frac{b_n^2}{m_n(d_p)^2}\right)^{1/2}. \tag{4}
```

## An integer certificate for the low frequencies

Each line of [angular-coefficients.txt](../../../../research/archives/boundary-2026-12-18/angular-coefficients.txt) gives three integers specifying $`\cos d_l`$, $`\cos t_l`$ and $`w_l`$ with respective denominators $`10^{15},10^{15},10^{13}`$. Put
```math
 S_n=\sum_l w_l m_n(d_l)\cos(nt_l).
```
The certificate verifies
```math
 \sum_l |w_l| E(d_l)\le 0.1695757,\qquad
 |1-S_n|\le10^{-7}\quad(n\in\mathcal N,\ n<540). \tag{5}
```
The coefficients were found by a numerical linear program. Only the rational numbers in the file are used for verification.

Let $`v_j=(270-|j|)_+`$ on the integers. Define $`h_n=\sum_j v_jv_{j+n}/\sum_j v_j^2`$. These are Fourier multipliers of convolution with the nonnegative trigonometric polynomial $`|\sum_j v_j e^{ijt}|^2/\sum_j v_j^2`$ against normalized circle measure. The kernel has integral 1, and $`0\le h_n\le1`$, $`h_n=0`$ for $`n\ge540`$. Convolve (3) with it and apply the result at $`t_l`$ with $`d=d_l`$, weighted by $`w_l`$. This proves
```math
 \left|\sum_n h_n S_n c_n\right|\le 0.1695757 C.
```
The remaining coefficients $`b_n=1-h_n S_n`$ have magnitude at most $`1-h_n+10^{-7}`$. Substituting this bound in (4) for $`p<1024`$ gives a total at most $`0.1089921 C`$ by the integer check. Above that cutoff $`b_n=1`$ and the geometric sum is at most $`(17/50)(2+\sqrt2)C/32\le 0.0362844 C`$. Adding proves (2).

To reproduce the arithmetic run
```
python3 -I [verify_angular.py](verify_angular.py)
```
The checker uses only integer arithmetic. With scale $`B=10^{22}`$ it rounds each Chebyshev recurrence step downward. The error in $`B T_n(t)`$ is at most $`n(n+1)/2`$ in these units, because an error made $`j`$ steps back is multiplied by $`U_j(t)`$, the second-kind Chebyshev polynomial bounded by $`j+1`$ on $`[-1,1]`$. This bound follows by summing $`j+1`$ unit complex exponentials. In (5), $`|m_n|\le5`$ and the rounded cosine divided by $`B`$ has absolute value less than 2, so $`10(n+1)^2/B`$ bounds the error in a product of the multiplier and a cosine. The square roots in the area formula and the norm sums are bounded on the required side by integer square roots with outward rounding.
