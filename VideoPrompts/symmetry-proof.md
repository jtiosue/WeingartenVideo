Make a manim video that displays the following on the screen.
Each equality should be displayed after half a second.

The first thing to note is that there is a orthogonal matrix $V$ such that $\Pi_{n-k} = V(\mathbb I - \Pi_k)V^T$, where we have $V^\dag = V^T$.

$$
\begin{aligned}
nf_1(r) &= \int_{\mathrm U(n)} \text{Tr}(W) ~ \mathrm d U \\
nf_1(1-r) &= \int_{\mathrm U(n)} \mathrm{Tr}(\Pi_{n-k} UU^T \Pi_{n-k} \bar U \bar U^T \Pi_{n-k}) ~ \mathrm d U \\
&= \int_{\mathrm U(n)} \mathrm{Tr}(V(\mathbb I - \Pi_k)V^\dag UU^T V(\mathbb I - \Pi_k)V^\dag \bar U \bar U^T V(\mathbb I - \Pi_k)V^\dag) ~ \mathrm d U \\
&= \int_{\mathrm U(n)} \mathrm{Tr}((\mathbb I - \Pi_k)V^\dag UU^T V(\mathbb I - \Pi_k)V^\dag \bar U \bar U^T V(\mathbb I - \Pi_k)) ~ \mathrm d U \\
&= \int_{\mathrm U(n)} \mathrm{Tr}((\mathbb I - \Pi_k)(V^T U) (V^T U)^T (\mathbb I - \Pi_k)(V^T \bar U) (V^T \bar U)^T (\mathbb I - \Pi_k)) ~ \mathrm d U \\
&= \int_{\mathrm U(n)} \mathrm{Tr}((\mathbb I - \Pi_k) U U^T (\mathbb I - \Pi_k)\bar U \bar U^T (\mathbb I - \Pi_k)) ~ \mathrm d U \\
&= \int_{\mathrm U(n)} \mathrm{Tr}((\mathbb I - \Pi_k) U U^T (\mathbb I - \Pi_k)\bar U \bar U^T) ~ \mathrm d U \\
&= \int_{\mathrm U(n)} \mathrm{Tr} \bigg[
    UU^T \bar U \bar U^T - \Pi_k U U^T \bar U \bar U^T -  U U^T \Pi_k \bar U \bar U^T + \Pi_k UU^T \Pi_k \bar U \bar U^T
\bigg] \\
&= \int_{\mathrm U(n)} \mathrm{Tr} \bigg[
    \mathbb I - \Pi_k -  U U^T \Pi_k \bar U \bar U^T + \Pi_k UU^T \Pi_k \bar U \bar U^T
\bigg] \\
&= \int_{\mathrm U(n)} \mathrm{Tr} \bigg[
    \mathbb I - \Pi_k -  \Pi_k \bar U \bar U^T U U^T + \Pi_k UU^T \Pi_k \bar U \bar U^T
\bigg] \\
&= \int_{\mathrm U(n)} \mathrm{Tr} \bigg[
    \mathbb I - \Pi_k -  \Pi_k + \Pi_k UU^T \Pi_k \bar U \bar U^T
\bigg] \\
&= n -2k + \int_{\mathrm U(n)} \mathrm{Tr}(W) ~\mathrm d U\\
&= n -2k + n f_1(r) \\
\end{aligned}
$$
Divide by $n$ to get $f_1(r) - f_1(1-r) = 2r-1$.

Then, once it is done, highlight and slightly enlarge the $(V^T U)$ terms,
and remove all the lines except
$$
\int_{\mathrm U(n)} \mathrm{Tr}((\mathbb I - \Pi_k)(V^T U) (V^T U)^T (\mathbb I - \Pi_k)(V^T \bar U) (V^T \bar U)^T (\mathbb I - \Pi_k)) ~ \mathrm d U \\
= \int_{\mathrm U(n)} \mathrm{Tr}((\mathbb I - \Pi_k) U U^T (\mathbb I - \Pi_k)\bar U \bar U^T (\mathbb I - \Pi_k)) ~ \mathrm d U 
$$
with $(V^TU)$ still highlighted.

Then on a new line after two seconds, show the equation
$$
\int_{\mathrm U(n)} g(VU) ~\mathrm d U = \int_{\mathrm U(n)} g(U) ~\mathrm d U \\\\
\mathrm d U = \text{Haar measure}
$$