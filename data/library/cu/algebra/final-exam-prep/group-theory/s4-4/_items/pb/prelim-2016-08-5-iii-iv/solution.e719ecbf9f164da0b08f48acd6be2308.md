### (iii) Count the ratios by finding the kernel of a map

On $H=\F_{q^m}^{\times}$ define $d(\alpha)=\alpha/\sigma(\alpha)$. All denominators are nonzero because $\sigma$ is a @[field automorphism]cu:algebra:final-exam-prep:group-theory:s4-3:df:field-extension-notation. Since multiplication is commutative and $\sigma$ preserves products,

$$
d(\alpha\beta)=\frac{\alpha\beta}{\sigma(\alpha)\sigma(\beta)}
=d(\alpha)d(\beta).
$$

So $d$ is a @[homomorphism]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms, and the set $S$ in the question is exactly its image. Its kernel consists of those $\alpha$ satisfying $\alpha/\sigma(\alpha)=1$, or $\alpha=\sigma(\alpha)$. By the supplied fixed-field fact these are precisely the nonzero elements of $\F_q$, of which there are $q-1$.

The fibers over image elements are cosets of the kernel by the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso. Thus the $q^m-1$ elements of the domain occur in fibers of size $q-1$, giving

$$
\boxed{|S|=\frac{q^m-1}{q-1}=1+q+\cdots+q^{m-1}.}
$$

### (iv) Every ratio has norm one, and these exhaust the kernel

Take any $\alpha\in H$. Using the given formula for the norm and the fact that $\sigma$ preserves division,

$$
N(d(\alpha))=\prod_{j=0}^{m-1}
  \frac{\sigma^j(\alpha)}{\sigma^{j+1}(\alpha)}
=\frac{\alpha}{\sigma^m(\alpha)}=1.
$$

In the product each denominator cancels the next numerator, and the last equality uses $\sigma^m=\id$. Since every element of $S$ has the form $d(\alpha)$, this proves $S\subseteq\ker N$.

By the supplied surjectivity, the image of $N$ has $q-1$ elements. Writing the kernel count for $N$ gives $|H|=|\ker N|\,|\operatorname{im}N|$, hence

$$
q^m-1=|\ker N|(q-1),\qquad |\ker N|=\frac{q^m-1}{q-1}=|S|.
$$

A finite set cannot properly contain a subset of the same size, so $\boxed{S=\ker N}$. This includes $m=1$, when the common size is one.
