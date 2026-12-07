### (a) The Sylow subgroups in $G$ and $U$ coincide

Choose $P$ that is Sylow in both groups, as the hypothesis permits. Every element of $\Syl_p(G)$ is $gPg^{-1}$ for some $g\in G$ by @[Sylow conjugacy]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-conjugacy. Since $P\le U$ and $U$ is normal in $G$, this conjugate lies in $U$. Its order equals $|P|$, the largest power of $p$ dividing $|U|$, so it is Sylow in $U$.

Conversely, every member of $\Syl_p(U)$ is a subgroup of $G$ of order $|P|$. But $P$ is also Sylow in $G$, so $|P|$ is the full $p$-part of $|G|$. Thus each of those subgroups is Sylow in $G$ by the @[definition of Sylow subgroups]cu:algebra:final-exam-prep:group-theory:s4-5:df:sylow-language. This proves both inclusions.

### (b) Transitively permuting the subgroups forces there to be just one

Conjugation by $H$ preserves $U$ and preserves subgroup orders, so it gives an action on $\Syl_p(U)$. Put $n=|\Syl_p(U)|$. The conjugation action of $U$ on this same set is always transitive by Sylow conjugacy. Hence $n$ divides $|U|$ by @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits. If $H$ also @[acts transitively]cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action, the @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit of any one Sylow subgroup under $H$ has size $n$, so $n$ also divides $|H|$. More explicitly, if $Q\in\Syl_p(U)$, the two transitive actions give $|U|=n\,|N_U(Q)|$ and $|H|=n\,|N_H(Q)|$, since the elements fixing $Q$ are precisely its normalizers in the acting group. Thus $n$ divides $\gcd(|U|,|H|)=1$, forcing $n=1$. The unique Sylow subgroup is @[normal in U]cu:algebra:final-exam-prep:group-theory:s4-5:th:sylow-normal and belongs to $\Syl_p(G)$ by (a).

Conversely, suppose some $Q\in\Syl_p(G)$ is normal in $U$. By (a) it is Sylow in $U$, and all other Sylow subgroups of $U$ are its $U$-conjugates. @[Normality]cu:algebra:final-exam-prep:group-theory:s3-1:df:normality means every one of those conjugates equals $Q$. Thus $\Syl_p(U)=\{Q\}$. The action of $H$ on this singleton has one orbit, exactly the claimed transitivity.
