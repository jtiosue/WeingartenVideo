Make a manim video showing

$$
\begin{aligned}
    2r-1
    &= f_\ell(r) - f_\ell(1-r)  \\
    &= \sum_{d=\ell+1}^{2\ell}\alpha_d^{(\ell)} \left(r^d - (1-r)^{d}\right)\\
    &= \sum_{d=\ell+1}^{2\ell}\alpha_d^{(\ell)} r^d - \sum_{d=\ell+1}^{2\ell}\alpha_d^{(\ell)} \sum_{j=0}^d \binom{d}{j}(-r)^j\\
    &= \dots
\end{aligned}
$$
Each equality should be revealed one at a time with one second in between.

Then show:

"Equating the degrees in $r$:

1. $1 = \sum_{j=\ell+1}^{2\ell}\alpha_j^{(\ell)}$,
1. $2 = \sum_{j=\ell+1}^{2\ell} j \alpha_j^{(\ell)}$,
1. For $2 \leq d \leq \ell$, $0 = \sum_{j=\ell+1}^{2\ell} \binom{j}{d}\alpha_j^{(\ell)}$,
1. For $\ell+1 \leq d \leq 2\ell$, $\alpha_d^{(\ell)} = (-1)^d \sum_{j=d}^{2\ell} \binom{j}{d} \alpha_j^{(\ell)} $.

"