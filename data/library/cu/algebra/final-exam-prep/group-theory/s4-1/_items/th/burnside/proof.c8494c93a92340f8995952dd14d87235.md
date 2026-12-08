The strategy is to count the number $N$ of pairs $(g,x)$ such that $g\cdot x=x$ and compare them.

1. Count pairs $(g,x)$ with $g\cdot x=x$ first by $g$.  For a fixed $g$, $X^g=\set{x\in X: g\cdot x = x}$.  Then sum over possible $g\in G$.  This gives $$N = \sum_{g\in G} |X^g|.$$

2. Count pairs $(g,x)$ with $g\cdot x=x$ first by $x$.  Let $x\in X$ be fixed.  Then the $g$ that fix x is given by $\Stab_G(x)$.  For each $y\in \Orb_G(x)$, we have $$|\Orb_G(y)||\Stab_G(y)| = |G|,$$ so the number of pairs introduced by each orbit is $|G|/|\Orb_G(y)|$ and multiplied by the number of orbits we have $|G|$ pairs introduced by each orbit.  So we have $$n_\text{Orbits} = N/|G|$$

3. Substitute for $N$ for the formula in part 2.
