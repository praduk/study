### Turn a left inverse into a two-sided inverse

Fix $a\ne0$. The hypothesis supplies a @[left inverse]cu:algebra:final-exam-prep:ring-theory:s7-1:df:one-sided-inverse $b$, so $ba=1$. To prove $a$ is invertible we still need $ab=1$. Multiplication need not commute in $R$, so we need a reason we can reverse the product.

We can apply the hypothesis to $b$ itself. Indeed, $b=0$ would give $ba=0$, whereas $ba=1\ne0$. Choose $c$ with $cb=1$. Associate the three factors in $cba$ in the two possible ways:

$$
c=c(ba)=(cb)a=a.
$$

Thus $a$ is the left inverse of $b$ that we just found. Substituting $a$ for $c$ in $cb=1$ gives $ab=1$. Together with $ba=1$ this proves that every nonzero $a$ has a two-sided inverse, exactly the defining property of a @[division ring]cu:algebra:final-exam-prep:ring-theory:s7-1:df:division-ring.
