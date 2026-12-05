**Strategy.** Test coprime-order commutation using a reflection and an odd-order rotation.

If $n=2^a$, then $|D_{2n}|=2^{a+1}$, so it is a finite $2$-group and is nilpotent.

Conversely, if $n$ has an odd prime divisor $q$, then $a=r^{n/q}$ has order $q$, while $s$ has order $2$. In a finite nilpotent group, elements of relatively prime orders commute: they lie in products of disjoint normal Sylow factors. Here $sas^{-1}=a^{-1}\ne a$, since $a$ has odd order greater than $1$. This contradiction proves that no odd prime divides $n$, so $n$ is a power of $2$.

**Sources** · @[Notation and conventions]cu:algebra:midterm-3:foundations:rk:mt3-notation · @[Nilpotence-class bound for finite p-groups]cu:algebra:final-exam-prep:group-theory:s6-1:th:nilpotent-p · @[Four characterizations of finite nilpotence]cu:algebra:final-exam-prep:group-theory:s6-1:th:nilpotent-finite · @[the internal direct-product criterion]cu:algebra:final-exam-prep:group-theory:s5-4:th:internal-product · @[Lagrange’s theorem and the index formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:lagrange.
