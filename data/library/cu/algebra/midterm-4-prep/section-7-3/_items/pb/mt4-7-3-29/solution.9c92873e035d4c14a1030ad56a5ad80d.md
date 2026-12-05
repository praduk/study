Write $N=\{a\in R:a^k=0 \text{ for some }k\ge1\}$ for the set called the @[nilradical]cu:algebra:midterm-4-prep:section-7-3:df:mt4-nilradical. It contains $0$, since $0^1=0$. We check the @[ideal test]cu:algebra:final-exam-prep:ring-theory:s7-3:df:maps-ideals.

Take $a,b\in N$. By @[nilpotence]cu:algebra:final-exam-prep:ring-theory:s7-1:df:ring-terminology, choose $m,n\ge1$ with $a^m=b^n=0$. In the @[binomial expansion]cu:algebra:midterm-4-prep:section-7-3:pb:mt4-7-3-25 of $(a-b)^{m+n-1}$ each term contains $a^k(-b)^{m+n-1-k}$. If $k\ge m$ then $a^k=0$. If $k<m$, then $m+n-1-k\ge n$ and the power of $-b$ vanishes by the @[ring sign rules]cu:algebra:final-exam-prep:ring-theory:s7-1:th:ring-signs. Thus $a-b\in N$. Replacing $-b$ by $b$ proves the same bound for $a+b$.

For $r\in R$, commutativity gives $(ra)^m=r^m a^m=0$ as in @[Exercise 7.1.14(b)]cu:algebra:midterm-4-prep:section-7-1:pb:mt4-7-1-14. Hence $ra\in N$. These checks prove that $N$ is an ideal.
