A **function** or **map** $f:X\to Y$ assigns exactly one value $f(x)\in Y$ to every $x\in X$. The input set $X$ is the **domain** and the specified output set $Y$ is the **codomain**. The rule $x\mapsto f(x)$ is **well-defined** when each allowed input has one unambiguous value in the codomain. The **graph** of $f$ is the set of @[ordered pairs]cu:algebra:final-exam-prep:df:products-and-relations $(x,f(x))$ for $x\in X$.

For $A\subseteq X$, the **image** $f(A)$ consists of all $f(x)$ with $x\in A$. The image or **range** of $f$ is $f(X)$. For $B\subseteq Y$, the **preimage** $f^{-1}(B)$ consists of all $x\in X$ with $f(x)\in B$. The **fiber** over $y$ is $f^{-1}(\{y\})$. A preimage *of an element* $y$ is any $x$ with $f(x)=y$.

The **restriction** $f|_A:A\to Y$ uses the same rule on $A$. The **inclusion** $A\hookrightarrow X$ sends each $a$ to itself. The **identity map** $\id_X$ sends $x$ to $x$ for every $x\in X$. If $g:Y\to Z$, the **composition** $g\circ f:X\to Z$ is given by $(g\circ f)(x)=g(f(x))$.

**Pointwise** means at each input separately. For example, if the values can be added, pointwise addition is $(f+g)(x)=f(x)+g(x)$. A map fixes $A$ **pointwise** if $f(a)=a$ for every $a\in A$.
