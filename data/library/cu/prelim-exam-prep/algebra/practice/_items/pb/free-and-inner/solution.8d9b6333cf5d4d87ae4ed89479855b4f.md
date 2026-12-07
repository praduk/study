### A proper subgroup of index two in any nontrivial free group

Let $F$ have a free basis $X$. Because $F$ is nontrivial, $X$ is nonempty. Pick $x_0\in X$, send it to the nonidentity element of $C_2$, and send all other basis elements to the identity. The @[universal property of a free group]cu:algebra:final-exam-prep:group-theory:s6-3:th:free-universal says that this assignment extends to a homomorphism $\phi:F\to C_2$. Its image contains the nonidentity element, which generates $C_2$, so $\phi$ is onto.

Let $H=\ker\phi$. Then $x_0\notin H$, so $H$ is proper. By the @[first isomorphism theorem]cu:algebra:final-exam-prep:group-theory:s3-3:th:first-iso, $F/H\cong C_2$. In concrete terms, the two cosets are the words mapped to the identity and the words mapped to the other element of $C_2$. Thus $[F:H]=2$, even when the free basis is infinite.

### Undo the conjugation action by changing one coordinate

In the @[semidirect product]cu:algebra:final-exam-prep:group-theory:s5-5:df:semidirect, the second coordinate $b$ acts on the next first coordinate $a'$ by conjugating it. Thus

$$
(a,b)(a',b')=(aba'b^{-1},\,bb').
$$

To obtain the ordinary @[direct product]cu:algebra:final-exam-prep:group-theory:s5-1:df:direct-product, try storing the product $ab$ in the first coordinate and retaining $b$ in the second. Set $T(a,b)=(ab,b)$. For the product on the left above, the first coordinate after applying $T$ becomes

$$
(aba'b^{-1})(bb')=ab\,a'b'=(ab)(a'b').
$$

The second coordinate is $bb'$, so this gives exactly $T(a,b)T(a',b')$ under coordinatewise multiplication. Thus $T$ is a homomorphism. Given any desired $(u,v)$, we must take $b=v$ and then $a=uv^{-1}$ to recover $ab=u$. This gives a unique preimage, proving $T$ is an isomorphism.

### A different action that produces a nonabelian group

Take $G=C_4$ and let a generator of the second copy act on the first by inversion. Inversion is an automorphism here because the first group is abelian. Applying it twice fixes every element, so its fourth power is also the identity. Therefore it respects the defining relation of the acting $C_4$ and determines an action.

Write $a$ for the embedded generator of the first copy and $b$ for that of the second. The action says $bab^{-1}=a^{-1}$. Since $a$ has order four, $a^{-1}\ne a$, so $a$ and $b$ do not commute. Thus the resulting semidirect product cannot be isomorphic to $C_4\times C_4$, where every pair commutes.
