### Identify all the idempotents in the product

Look for a property that distinguishes $e$ and $f$ and is preserved by ring automorphisms. Both are @[idempotents]cu:algebra:final-exam-prep:ring-theory:s7-1:df:idempotent, meaning that squaring either leaves it fixed. In the @[domain]cu:algebra:final-exam-prep:ring-theory:s7-1:df:domains-subrings $A$, an idempotent $a$ satisfies $a(a-1)=0$, forcing $a=0$ or $a=1$. Since multiplication in a @[product ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:product-ring is coordinatewise, the complete list of idempotents of $R$ is

$$
(0,0),\quad (1,0)=e,\quad(0,1)=f,\quad(1,1).
$$

### Determine which idempotents an automorphism can exchange

If $u^2=u$, then $\phi(u)^2=\phi(u^2)=\phi(u)$. The inverse map has the same property, so a @[ring automorphism]cu:algebra:final-exam-prep:ring-theory:s7-3:df:ring-automorphism permutes this four-element list. It fixes zero because it preserves addition. In detail, $\phi(0)=\phi(0+0)=\phi(0)+\phi(0)$, and subtracting $\phi(0)$ gives $\phi(0)=0$. It also fixes $1_R=(1,1)$: for any $r=\phi(s)$, we have $\phi(1_R)r=\phi(s)=r$ and likewise $r\phi(1_R)=r$. @[Surjectivity]cu:algebra:final-exam-prep:df:surjective-map lets $r$ range over all of $R$, so $\phi(1_R)$ is its @[multiplicative identity]cu:algebra:final-exam-prep:ring-theory:s7-1:df:multiplicative-identity.

Only $e$ and $f$ remain. @[Injectivity]cu:algebra:final-exam-prep:df:injective-map forces their images to be distinct, so either both are fixed or they are interchanged.
