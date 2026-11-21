Create a manim video that takes 5 seconds to slowly character by character reveal this entire equation and description below. 
Be sure to include appropriate indenting following `\qquad`. 
Furthermore, color all variables consistently.
For example, make $k$ blue, $r$ red, and $n$ green throughout.
Choose another color for $\ell$, Wg, $C_i$, and the kronecker deltas $\delta$.

After the five seconds, stay stagnent for one second and then show a large scared emoji (😨) in the empty space on the middle right of the screen.

---

Asymptotically in $n\to\infty$, for all $k = rn\in \{1,\dots, n\}$, and for all $\ell \in \mathbb N$, compute
$$
\begin{aligned}
&\sum_{i_1,\dots,i_{2\ell}=1}^k \sum_{i_1',\dots,i_{2\ell}'=1}^k \sum_{j_1,\dots,j_{2\ell}=1}^n \sum_{j_1',\dots,j_{2\ell}'=1}^n \sum_{\sigma,\tau \in S_{2\ell}} \text{Wg}(\sigma\tau^{-1},n)\\
    &\qquad \times \delta_{i_{2\ell}', i_1} \delta_{i_1',i_2}\delta_{i_2',i_3}\dots \delta_{i_{2\ell-1}', i_{2\ell}} \\
    &\qquad \times \delta_{j_1,j_2}\delta_{j_1',j_2'}\dots \delta_{j_{2\ell-1},j_{2\ell}}\delta_{j_{2\ell-1}',j_{2\ell}'}\\
    &\qquad \times \delta_{i_1,i_{\sigma(1)}'} \dots \delta_{i_{2\ell},i_{\sigma(2\ell)}'}\\
    &\qquad \times \delta_{j_1,j_{\tau(1)}'} \dots \delta_{j_{2\ell},j_{\tau(2\ell)}'}
\end{aligned}
$$
where $S_{2\ell}$ denotes permutations, 
$$
\mathrm{Wg}(\sigma, n) = \frac{1}{n^{q+|\sigma|}} \prod_i (-1)^{|c_i^{(\sigma)}|-1}C_{|c_i^{(\sigma)}| - 1},
$$
$C_i$ is the $i^{\rm th}$ Catalan number, and $c_i^{(\sigma)}$ is the cyclic decomposition of the permutation $\sigma$.

