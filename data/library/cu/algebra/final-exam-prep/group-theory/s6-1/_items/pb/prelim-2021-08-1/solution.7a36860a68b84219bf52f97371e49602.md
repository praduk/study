**Strategy.** Apply the normal-complement hypothesis twice, starting with a Sylow subgroup. Compare its order with the second complement.

1. **Take the first complement.** Fix a prime $p\mid |G|$ and a @[Sylow subgroup]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language $P$. Take a normal @[complement]cu:algebra:final-exam-prep:group-theory:s5-5:df:complement $N$ to $P$. By the @[subgroup product formula]cu:algebra:final-exam-prep:group-theory:s3-2:th:product-size, $|N|=|G|/|P|$.

2. **Complement the complement.** Now use the hypothesis a second time, this time on $N$. Its normal complement $M$ has order $|G|/|N|=|P|$, so $M$ is a normal Sylow $p$-subgroup.

3. **Apply finite nilpotence.** @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy gives $M=P$. This works for every $p$, so the @[finite nilpotence criterion]cu:algebra:final-exam-prep:group-theory:s6-1:th:nilpotent-finite gives the result; the trivial group also satisfies it.
