Make a manim video showing the following equation on the screen.
$$
\alpha_{d}^{(\ell)} = 2 (-1)^{d-\ell-1} \binom{2 \ell-1}{\ell-1} \binom{\ell}{d-\ell-1} \frac{2\ell-d+1}{(d-1) d}
$$

Then after two seconds, show

$$
f_\ell(r) = \sum_{d=\ell+1}^{2\ell} \alpha_d^{(\ell)} r^d
$$

Then after two seconds, show an animation where the $\alpha_d^{(\ell)}$ coefficients in both equations are simultaneously enlarged and highlighted.


Then after two seconds, show the equation

$$
f_\ell(r) = r^{\ell+1} C_\ell ~ {}_2F_1(1-\ell, \ell; \ell+2, r)
$$
and add a roll in effect.

Then after two seconds,
animate $r^{\ell+1} C_\ell ~ {}_2F_1(1-\ell, \ell; \ell+2, r)$ moving as the whole screen turns into the screen:

$$
\begin{aligned}
&\frac{1}{n}\sum_{i_1,\dots,i_{2\ell}=1}^k \sum_{i_1',\dots,i_{2\ell}'=1}^k \sum_{j_1,\dots,j_{2\ell}=1}^n \sum_{j_1',\dots,j_{2\ell}'=1}^n \sum_{\sigma,\tau \in S_{2\ell}} \text{Wg}(\sigma\tau^{-1},n)\\
    &\qquad \times \delta_{i_{2\ell}', i_1} \delta_{i_1',i_2}\delta_{i_2',i_3}\dots \delta_{i_{2\ell-1}', i_{2\ell}} \\
    &\qquad \times \delta_{j_1,j_2}\delta_{j_1',j_2'}\dots \delta_{j_{2\ell-1},j_{2\ell}}\delta_{j_{2\ell-1}',j_{2\ell}'}\\
    &\qquad \times \delta_{i_1,i_{\sigma(1)}'} \dots \delta_{i_{2\ell},i_{\sigma(2\ell)}'}\\
    &\qquad \times \delta_{j_1,j_{\tau(1)}'} \dots \delta_{j_{2\ell},j_{\tau(2\ell)}'} \\\\
    &\xrightarrow{n\to\infty}{r^{\ell+1} C_\ell ~ {}_2F_1(1-\ell, \ell; \ell+2, r)}
\end{aligned}
$$