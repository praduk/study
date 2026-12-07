1. **Choose a pivot.** The zero matrix already works. Otherwise, among nonzero entries obtainable by swapping rows or columns, changing signs, and adding an integer multiple of one row or column to another, choose the least absolute value $d$. Move it to the top left with positive sign.

2. **Clear its row and column.** If an entry in either were not divisible by $d$, @[integer division]cu:algebra:final-exam-prep:th:division-with-remainder would produce a smaller positive remainder by an allowed operation. Each is therefore divisible by $d$ and can be cleared.

3. **Continue on a smaller block.** If some remaining entry $b$ were not divisible by $d$, add its row to the first row, then subtract a multiple of the first column from its column to produce a smaller positive entry. Thus $d$ divides the entire remaining block. Repeat on that block, whose entries stay multiples of $d$ under all its operations. The resulting successive pivots satisfy the asserted divisibility.
