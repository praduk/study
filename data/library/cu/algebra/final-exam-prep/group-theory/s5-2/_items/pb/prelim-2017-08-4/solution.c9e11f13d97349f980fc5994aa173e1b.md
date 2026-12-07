### Lift an independent copy of the standard basis

Surjectivity of $\alpha$ implies $G$ is abelian: any two of its elements are images of commuting elements of $\Z^n$. Write its operation additively. Let $e_1,\ldots,e_n$ be the @[standard free abelian basis]cu:algebra:final-exam-prep:group-theory:s5-2:df:free-abelian-rank of $\Z^n$. For each $i$, choose $v_i\in\Z^n$ with $\alpha(v_i)=\beta(e_i)$. These choices exist because $\alpha$ is onto.

If integers $a_i$ satisfy $\sum_i a_iv_i=0$, applying $\alpha$ gives $\beta(\sum_i a_ie_i)=0$. Injectivity of $\beta$ then gives $\sum_i a_i e_i=0$, so all $a_i=0$. The same independence holds over $\Q$: any rational relation could be multiplied by a common denominator to produce a nontrivial integer relation. Thus $v_1,\ldots,v_n$ form a basis of $\Q^n$ by the @[dimension criterion]cu:algebra:final-exam-prep:group-theory:s4-4:rk:finite-basis-tools.

### The surjection has trivial kernel

Take $w\in\ker\alpha$. Express $w$, viewed in $\Q^n$, in that basis. Clearing the denominators gives some positive integer $d$ and integers $b_i$ such that

$$
d w=\sum_i b_iv_i.
$$

Apply $\alpha$. From $w\in\ker\alpha$ and $\alpha(v_i)=\beta(e_i)$ we get

$$
\begin{aligned}
0=d\alpha(w)&=\alpha(dw)=\sum_i b_i\alpha(v_i)\\
&=\sum_i b_i\beta(e_i)
=\beta\left(\sum_i b_ie_i\right).
\end{aligned}
$$

As before all $b_i=0$, giving $dw=0$. Since the coordinates of $w$ are integers and $d>0$, this forces $w=0$.

Thus $\alpha$ is both onto and injective by the @[kernel criterion]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso, giving $G\cong\Z^n$. This type is realized by taking both maps to be the identity. If $n=0$, the source is trivial, so surjectivity directly gives the same conclusion.
