### Translate primality into a divisibility claim

Let $p$ be irreducible in the UFD $R$. Membership in the @[principal ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:principal-ideal $(p)$ means exactly @[divisibility]cu:algebra:final-exam-prep:ring-theory:s8-1:df:divisibility by $p$. The @[ideal]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ideal is proper: if it contained $1$, then $1=pr$ would make $p$ a @[unit]cu:algebra:final-exam-prep:ring-theory:s7-1:df:unit, whereas an irreducible is a nonunit. To show $(p)$ is a @[prime ideal]cu:algebra:final-exam-prep:ring-theory:s7-4:df:prime-ideal, take $ab\in(p)$ and show that $p\mid a$ or $p\mid b$.

### Locate the factor $p$ in a factorization of $ab$

If $a=0$ or $b=0$, that factor belongs to $(p)$ since $0=p\cdot0$. Otherwise $ab\ne0$ in the @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings. Write $ab=pc$ with $c\ne0$. Factor $a,b,c$ into @[irreducibles]cu:algebra:final-exam-prep:ring-theory:s8-1:df:irreducible-element, writing a unit as just its unit factor with no irreducibles. The expression $pc$ supplies a factorization of $ab$ that includes $p$. Multiplying the factorizations of $a$ and $b$ gives another factorization of the same element.

In symbols, if $a=u\prod_i a_i$, $b=v\prod_j b_j$ and $c=w\prod_k c_k$ with the leading letters denoting units, the two lists of irreducibles appear in

$$
(uv)\Bigl(\prod_i a_i\Bigr)\Bigl(\prod_j b_j\Bigr)
=w\,p\prod_k c_k.
$$

The empty product here equals one, covering unit factors.

By @[unique factorization]cu:algebra:final-exam-prep:ring-theory:s8-3:df:ufd-definition, some factor in this second list is @[associated to]cu:algebra:final-exam-prep:ring-theory:s8-1:df:associates $p$. That factor comes from $a$ or from $b$. Since an associate has the form $up$ with $u$ a unit, the corresponding element is divisible by $p$. Thus $a\in(p)$ or $b\in(p)$, exactly as required.
