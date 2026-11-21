Create a manim video showing the following:

$$
\begin{aligned}
\int_{U \in \mathrm U(n)} \text{Tr}(W^\ell)~\mathrm dU&\sim\sum_{i_1,\dots,i_{2\ell}=1}^k \sum_{i_1',\dots,i_{2\ell}'=1}^k \sum_{j_1,\dots,j_{2\ell}=1}^n \sum_{j_1',\dots,j_{2\ell}'=1}^n \sum_{\sigma,\tau \in S_{2\ell}} \text{Wg}(\sigma\tau^{-1},n)\\
    &\qquad \times \delta_{i_{2\ell}', i_1} \delta_{i_1',i_2}\delta_{i_2',i_3}\dots \delta_{i_{2\ell-1}', i_{2\ell}} \\
    &\qquad \times \delta_{j_1,j_2}\delta_{j_1',j_2'}\dots \delta_{j_{2\ell-1},j_{2\ell}}\delta_{j_{2\ell-1}',j_{2\ell}'}\\
    &\qquad \times \delta_{i_1,i_{\sigma(1)}'} \dots \delta_{i_{2\ell},i_{\sigma(2\ell)}'}\\
    &\qquad \times \delta_{j_1,j_{\tau(1)}'} \dots \delta_{j_{2\ell},j_{\tau(2\ell)}'}\\\\
 \mathrm{Wg}(\sigma, n) &\sim \frac{1}{n^{q+|\sigma|}} \prod_i (-1)^{|c_i^{(\sigma)}|-1}C_{|c_i^{(\sigma)}| - 1}
\end{aligned}
$$

Then, after two seconds, highlight and slightly enlarge all of the Kronecher delta symbols.
At the same time, show in the corner the definition of the kronecher delta, $\delta_{ij} = \begin{cases}1&\text{if } i = j \\ 0 & \text{otherwise} \end{cases}$.
Also near the kronecker delta defintion, show the definition $r = k/n$.

Then after two more seconds, highlight the fraction $\frac{1}{n^{q+|\sigma|}}$ in a different color and slightly enlarge it.
Similarly highlight the $k$ and $n$ in the limits of the sum and in the parentheses inside of Wg in the same color and slightly enlarge them.

Then after two more seconds, show a brief animiation that covers part of the screen showing the following expressions:
$$
\text{Tr}\left((\Pi UU^T \Pi \bar U \bar U^T \Pi)^\ell\right) \leq \mathrm{Tr}\left((UU^T \bar U \bar U^T)^\ell\right) = \mathrm{Tr}(\mathbb I) = n
$$
Then after two seconds, remove this animation from the screen so that we just go back to the screen that we had.
