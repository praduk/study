For (a), use @cu:algebra:final-exam-prep:group-theory:s4-1:df:double-actions and @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits. The stabilizer of $s$ in $G\times G$ consists of pairs $(g,h)$ with $gs=sh$. Count by their common value $z\in Gs\cap sG$. Exactly $|G|/|Gs|$ choices of $g$ carry $s$ to $z$, since all such choices form a coset of the left stabilizer. Independently there are $|G|/|sG|$ choices of $h$. Thus the combined stabilizer has order

$$
|Gs\cap sG|\frac{|G|}{|Gs|}\frac{|G|}{|sG|}.
$$

Divide $|G\times G|=|G|^2$ by this order to obtain (a). For (b), apply @cu:algebra:final-exam-prep:group-theory:s4-1:th:burnside to the combined action. The fixed points of $(g,h)$ are precisely the elements displayed in the summand. Commutation of the two given actions is what makes the product action law hold.
