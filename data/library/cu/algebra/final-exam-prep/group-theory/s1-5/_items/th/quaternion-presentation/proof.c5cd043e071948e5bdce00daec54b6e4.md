Take $a=i,b=j$ in @[quaternion multiplication]cu:algebra:final-exam-prep:group-theory:s1-5:df:quaternions. Their squares are both $-1$, and $ij=-ji$ gives $j^{-1}ij=-i=i^{-1}$. They generate all eight elements.

For the reverse bound in the abstract @[presentation]cu:algebra:final-exam-prep:group-theory:s1-2:df:presentation, @[conjugation]cu:algebra:final-exam-prep:group-theory:s1-2:df:dihedral by $b^{-1}$ inverts $\langle a\rangle$, so conjugation by $b$ does too. Move every $b$ to the right using $ba=a^{-1}b$, replace $b^2$ with $a^2$, and use $b^{-1}=b^3$ because $b^4=a^4=1$.

The @[words]cu:algebra:final-exam-prep:group-theory:s1-2:df:group-word reduce to $a^u b^v$, $0\le u<4$, $v\in\{0,1\}$. There are at most eight representatives and the concrete @[group]cu:algebra:final-exam-prep:group-theory:s1-1:df:group realizes eight by @[the quaternion matrix model]cu:algebra:final-exam-prep:group-theory:s1-5:th:quaternion-model.
