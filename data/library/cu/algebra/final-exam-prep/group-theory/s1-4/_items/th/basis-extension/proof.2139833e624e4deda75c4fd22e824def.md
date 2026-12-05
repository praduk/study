Start with a finite spanning list of length $d$. Insert independent vectors one at a time. In a spanning expression for the next vector, some coefficient of a still unchosen list member must be nonzero. Otherwise that vector belongs to the span of the previous insertions, contradicting @[linear independence]cu:algebra:final-exam-prep:group-theory:s1-4:df:linear-independence.

Replace that member by the new vector. Solving the expression for the removed vector shows the modified list still spans. At most $d$ independent vectors can be inserted. In particular an independent family cannot contain more than $d$ members.

After inserting the whole family, discard dependent original list members one at a time. Each can be expressed in terms of the others, so the list still spans. When no redundant original member remains, the entire list is independent and hence is a basis by @[the basis definition]cu:algebra:final-exam-prep:group-theory:s1-4:df:ordered-basis.
