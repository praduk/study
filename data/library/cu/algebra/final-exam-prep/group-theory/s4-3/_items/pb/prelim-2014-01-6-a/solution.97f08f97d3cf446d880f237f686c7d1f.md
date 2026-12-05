**Strategy.** Use conjugation of transpositions twice, first to prove transitivity of the relation and then to transport an entire equivalence class.

1. **Check the equivalence relation.** Equality gives reflexivity and $(a\,b)=(b\,a)$ gives symmetry. For transitivity only three distinct letters need attention. If $(a\,b),(b\,c)\in G$, conjugating $(b\,c)$ by $(a\,b)$ gives $(a\,c)\in G$ by @cu:algebra:final-exam-prep:group-theory:s4-3:th:cycle-classes.

2. **Transport an equivalence class.** For $g\in G$, conjugation carries $(a\,b)$ to $(g(a)\,g(b))$, so $g$ maps the class of $a$ bijectively onto the class of $g(a)$ (use $g^{-1}$ for surjectivity). Given any two classes, transitivity supplies such a $g$ between representatives (@cu:algebra:final-exam-prep:group-theory:s1-7:df:transitive-action). The three properties being tested are the @[definition of an equivalence relation]cu:algebra:final-exam-prep:df:equivalence.
