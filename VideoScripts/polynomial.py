import re

from manim import DOWN, MathTex, Scene, Tex, VGroup, Write, config


SYMBOL_COLORS = {
    "r": "FC6255",
    "n": "83C167",
    r"\ell": "FFFF00",
    "W": "9467BD",
    "U": "1F77B4",
    "f": "FF7F0E",
    r"\alpha": "E6B4A8",
}
SYMBOL_PATTERN = re.compile(
    r"\\ell(?![A-Za-z])|\\alpha(?![A-Za-z])"
    r"|(?<![A-Za-z\\])[rnfWU](?![A-Za-z])"
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class Polynomial(Scene):
    def construct(self):
        self.camera.background_color = "#000000"
        template = config.tex_template.copy()
        template.add_to_preamble(r"\usepackage{xcolor}")
        template.add_to_preamble(r"\usepackage{mathtools}")

        polynomial = MathTex(
            color_symbols(r"f_\ell(r)"),
            color_symbols(
                r"\coloneqq\lim_{n\to\infty}\frac{1}{n}"
                r"\int_{U\in\mathrm U(n)}\operatorname{Tr}(W^\ell)\,\mathrm d U"
            ),
            color_symbols(r"=\sum_{d=\ell+1}^{2\ell}\alpha_d^{(\ell)}r^d"),
            tex_template=template,
            font_size=56,
            color="#FFFFFF",
        )
        polynomial.scale(min(1, 0.8 * config.frame_width / polynomial.width))

        question = Tex(
            color_symbols(r"But what are these $\alpha$ coefficients?"),
            tex_template=template,
            font_size=46,
            color="#FFFFFF",
        )
        question.scale(min(1, 0.8 * config.frame_width / question.width))
        VGroup(polynomial, question).arrange(DOWN, buff=0.9).move_to([0, 0, 0])

        self.play(Write(polynomial[0]), run_time=0.8)
        self.wait(2)
        self.play(Write(polynomial[1]), run_time=1.6)
        self.wait(2)
        self.play(Write(polynomial[2]), run_time=1.4)
        self.wait(2)
        self.play(Write(question), run_time=1.6)
        self.wait(3)
