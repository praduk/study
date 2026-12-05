Let $P:\N\to \text{Prop}$ be a function that maps an integer to a propsition.  Induction is the following:

$$
( P(0) \land ( \forall n\in N, P(0) \land P(1) \land \cdots P(n)\implies P(n+1) ) ) \implies \forall n\in \N, P(n).
$$

That is if a base caes $P(0)$ is true and $P(n)\implies P(n+1)$ under the hypothesis for all previous $n$, then $P(n)$ is true for all $n\in \N$.

The contrapositive of induction as a whole simplified is
$$
\exists n\in N, \lnot P(n) \implies \lnot P(0) \lor \lnot P(1) \lor \cdots \lnot P(n-1).
$$

That is, if $P(n)$ is not true for some $n\in N$, then atleast one of the prositions $P(0), P(1), \ldots P(n-1)$ is not true.
