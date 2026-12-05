**Strategy.** Compute the stabilizer of one ordered pair and test whether its orbit has the size of the entire product.

1. **Compute the pair stabilizer.** The @[stabilizer]cu:algebra:final-exam-prep:group-theory:s1-7:df:stabilizer of $(y,z)$ is exactly $G_y\cap G_z$, since fixing the ordered pair means fixing both coordinates. Its orbit has size $[G:G_y\cap G_z]$ by @[orbit–stabilizer]cu:algebra:final-exam-prep:group-theory:s4-1:th:actions-and-orbits.

2. **Compare with the factor orbits.** Applying that same theorem to the two given transitive actions gives $|Y|=[G:G_y]$ and $|Z|=[G:G_z]$.

3. **Test transitivity.** The product action is transitive exactly when the orbit of our one pair is all of $Y\times Z$. Since the sets are finite, that is equivalent to equality with $|Y||Z|$, as claimed.
