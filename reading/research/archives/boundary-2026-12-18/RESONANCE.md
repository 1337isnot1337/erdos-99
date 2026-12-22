> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/RESONANCE.md) · source SHA-256 `6af1bf82ca14d6d7bb55f3bac4ce300c89292113cd0960af60e7c45cdad56a76`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Which directions survive the one-ray test?

The last step in [RAYCUT](RAYCUT.md) leaves a question about a triangular lattice. Suppose the wall resultant is a nonzero multiple of the unit edge direction $`d=(x,y)`$ with $`y>0`$. When does the equation $`R\perp V`$ still allow such a resultant?

Here we assume the no-integer-period hypothesis of that note. We test whether the equation alone can rule out **every** middle direction. One compatible orientation suffices to stop that inference. This calculation makes no assumption that a packing or a loading with the specified data exists.

## The exact condition

Choose the lattice basis $`M=(d,e)`$, where $`e`$ is the counterclockwise rotation of $`d`$ by 60 degrees. Set $`s=y/\sqrt{3}`$. Direct inversion gives

```math
\alpha=M^{-1}(1,0)^{\mathsf T}=(x+s,-2s)^{\mathsf T},\qquad
(a,b)\cdot\alpha=ax+(a-2b)s.
```

An integer horizontal period exists exactly when both coordinates of $`\alpha`$ are rational. Multiplying by a common denominator proves sufficiency. Applying the inverse matrix to a period proves necessity. In this basis the equivalent pair of tests is $`x,s\in\mathbb Q`$.

With no integer period the resonant characters span at most a line. Two independent integer rows with integer evaluations on $`\alpha`$ would give a rational inverse system. For a translation $`Mu`$ the scalar product with $`d`$ is $`u_1+u_2/2`$. Therefore $`d\perp V`$ holds exactly when the resonance group contains a nonzero multiple of $`(2,1)`$. Its evaluation on $`\alpha`$ is twice the horizontal component. This proves the converse to the arithmetic implication in (2) of [RAYCUT](RAYCUT.md), under the stated hypotheses.

More explicitly, if $`x=p/q`$ in lowest terms with $`q>0`$, then $`s`$ is irrational. A resonance must have $`a=2b`$. The least positive multiplier of the primitive row is

```math
m=\frac{q}{\gcd(q,2)},\qquad
\{k\in\mathbb Z^2:k\cdot\alpha\in\mathbb Z\}=m\mathbb Z(2,1).
```

In particular, using just the primitive row as an integer-valued character would sometimes give the wrong answer. It does give the right kernel for real infinitesimal translations.

## Controls

- At $`x=1/3`$ we have $`s^2=8/27`$. There is no integer period. The primitive row evaluates to $`2/3`$ and the first resonant multiple is $`(6,3)`$. This is a middle direction since $`|x|<1/2`$.
- At $`x=0`$ the row $`(2,1)`$ itself resonates. The vertical direction also survives.
- At $`x=1/2`$ we get $`s=1/2`$, hence $`\alpha=(1,-1)`$. This violates the hypothesis. The bound on the angle alone would miss this issue.

Run `python3 -I -B resonance_check.py` here. The script compares two exact tests for individual characters over a finite range. The first computes in the quadratic extension given by $`s^2=(1-x^2)/3`$. The second uses the proposed generator. The computation also checks the inverse matrix, the excluded endpoints and the least positive multiplier.

The proof above supplies the general arithmetic statement. The finite check tests the formulas. Neither constructs a stationary source, proves the force and exact-ray hypotheses, nor excludes rational horizontal components by a geometric argument. A next step is to check what the stationary packing supplies along the remaining direction when $`m>1`$. Restricting to configurations with an integer period or assuming an absolutely continuous orientation law would miss the case at issue.
