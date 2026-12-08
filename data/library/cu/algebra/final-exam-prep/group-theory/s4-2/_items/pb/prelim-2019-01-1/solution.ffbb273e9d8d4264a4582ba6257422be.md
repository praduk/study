### Every nontrivial subgroup contains the same involution

In the @[quaternion group]cu:algebra:final-exam-prep:group-theory:s1-5:df:quaternions $Q_8=\{\pm1,\pm i,\pm j,\pm k\}$, the element $-1$ has order two, and each of $\pm i,\pm j,\pm k$ squares to $-1$. So if a subgroup contains any element other than $1$, it contains $-1$, either as that element or as its square.

### A faithful action needs at least eight points

An @[embedding]cu:algebra:final-exam-prep:group-theory:s1-6:df:homomorphisms $Q_8\hookrightarrow S_n$ gives a @[faithful action]cu:algebra:final-exam-prep:group-theory:s1-7:th:action-representation on $n$ letters. In particular, the permutation representing $-1$ cannot fix all $n$ letters, since a permutation fixing every point is the identity permutation, and injectivity would then identify $-1$ with $1$ in $Q_8$. Choose a letter $x$ moved by $-1$. Its @[stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer cannot contain $-1$. It cannot contain $\pm i$, $pm j$ or $\pm k$ because they square to -1 and -1 would stabilize $x$, a contradiction.  So the observation above forces the stabilizer to be trivial.

Now @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits gives $|\Orb_{Q_8}(x)|=8/1=8$. This @[orbit]cu:algebra:final-exam-prep:group-theory:s1-7:df:orbit lies inside the $n$ letters, proving $n\ge8$.

### An embedding that attains the bound

Let $Q_8$ @[act on]cu:algebra:final-exam-prep:group-theory:s1-7:df:actions its own eight elements by left multiplication. The permutation for $g$ sends the identity to $g$, so different group elements induce different permutations. Their compositions respect group multiplication. This is @[Cayley’s embedding]cu:algebra:final-exam-prep:group-theory:s4-2:th:cayley in $S_8$, and proves that the minimum is $\boxed{8}$.
