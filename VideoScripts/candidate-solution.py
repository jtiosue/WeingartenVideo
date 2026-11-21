import re

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    TAU,
    FadeIn,
    FadeOut,
    MathTex,
    ReplacementTransform,
    Scene,
    Succession,
    SurroundingRectangle,
    UpdateFromAlphaFunc,
    VGroup,
    Write,
    config,
    linear,
    smooth,
)


SYMBOL_COLORS = {
    "k": "58C4DD",
    "r": "FC6255",
    "n": "83C167",
    r"\ell": "FFFF00",
    r"\operatorname{Wg}": "C99CFF",
    "C": "FFAD66",
    r"\delta": "5CD0B3",
    "f": "FF7F0E",
    r"\alpha": "E6B4A8",
    "F": "A8B8FF",
}
SYMBOL_PATTERN = re.compile(
    r"\\operatorname\{Wg\}|\\ell(?![A-Za-z])"
    r"|\\delta(?![A-Za-z])|\\alpha(?![A-Za-z])"
    r"|(?<![A-Za-z\\])[knrfCF](?![A-Za-z])"
)
CLOSED_FORM = r"r^{\ell+1}C_\ell\,{}_2F_1(1-\ell,\ell;\ell+2,r)"


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class CandidateSolution(Scene):
    def construct(self):
        self.camera.background_color = "#000000"
        template = config.tex_template.copy()
        template.add_to_preamble(r"\usepackage{xcolor}")

        def equation(*parts, font_size=48):
            return MathTex(
                *(color_symbols(part) for part in parts),
                tex_template=template,
                font_size=font_size,
                color="#FFFFFF",
            )

        coefficients = equation(
            r"\alpha_d^{(\ell)}",
            r"\;=\;2(-1)^{d-\ell-1}"
            r"\binom{2\ell-1}{\ell-1}\binom{\ell}{d-\ell-1}"
            r"\frac{2\ell-d+1}{(d-1)d}",
        )
        coefficients.scale(
            min(1, 0.76 * config.frame_width / coefficients.width)
        )
        polynomial = equation(
            r"f_\ell(r)=\sum_{d=\ell+1}^{2\ell}\;",
            r"\alpha_d^{(\ell)}",
            r"\;r^d",
        )
        polynomial.scale(min(1, 0.76 * config.frame_width / polynomial.width))
        closed_form = equation(r"f_\ell(r)=", CLOSED_FORM)
        closed_form.scale(min(1, 0.76 * config.frame_width / closed_form.width))
        introduction = VGroup(coefficients, polynomial, closed_form).arrange(
            DOWN, buff=0.85
        )
        introduction.scale(
            min(1, 0.72 * config.frame_height / introduction.height)
        ).move_to([0, 0, 0])

        alpha_terms = [coefficients[0], polynomial[1]]
        highlights = VGroup(
            *(
                SurroundingRectangle(
                    term.copy().scale(1.18),
                    buff=0.08,
                    color="#E6B4A8",
                    stroke_width=2,
                    fill_color="#E6B4A8",
                    fill_opacity=0.12,
                ).set_z_index(-1)
                for term in alpha_terms
            )
        )

        sums = equation(
            r"\frac{1}{n}"
            r"\sum_{i_1,\dots,i_{2\ell}=1}^{k}"
            r"\sum_{i_1',\dots,i_{2\ell}'=1}^{k}"
            r"\sum_{j_1,\dots,j_{2\ell}=1}^{n}"
            r"\sum_{j_1',\dots,j_{2\ell}'=1}^{n}"
            r"\sum_{\sigma,\tau\in S_{2\ell}}"
            r"\operatorname{Wg}(\sigma\tau^{-1},n)",
        )
        delta_lines = [
            equation(
                r"\times\delta_{i_{2\ell}',i_1}"
                r"\delta_{i_1',i_2}\delta_{i_2',i_3}"
                r"\dots\delta_{i_{2\ell-1}',i_{2\ell}}"
            ),
            equation(
                r"\times\delta_{j_1,j_2}\delta_{j_1',j_2'}"
                r"\dots\delta_{j_{2\ell-1},j_{2\ell}}"
                r"\delta_{j_{2\ell-1}',j_{2\ell}'}"
            ),
            equation(
                r"\times\delta_{i_1,i_{\sigma(1)}'}"
                r"\dots\delta_{i_{2\ell},i_{\sigma(2\ell)}'}"
            ),
            equation(
                r"\times\delta_{j_1,j_{\tau(1)}'}"
                r"\dots\delta_{j_{2\ell},j_{\tau(2\ell)}'}"
            ),
        ]
        expansion = VGroup(sums, *delta_lines).arrange(
            DOWN, aligned_edge=LEFT, buff=0.3
        )
        for line in delta_lines:
            line.shift(RIGHT * 0.65)
        limit = equation(r"\xrightarrow{n\to\infty}\;", CLOSED_FORM)
        finale = VGroup(expansion, limit).arrange(
            DOWN, aligned_edge=LEFT, buff=0.65
        )
        finale.scale(
            min(
                0.8 * config.frame_width / finale.width,
                0.8 * config.frame_height / finale.height,
            )
        ).move_to([0, 0, 0])

        self.play(Write(coefficients), run_time=2)
        self.wait(2)
        self.play(Write(polynomial), run_time=1.4)
        self.wait(2)
        self.play(
            *(term.animate.scale(1.18) for term in alpha_terms),
            FadeIn(highlights),
            run_time=0.8,
        )
        self.wait(2)

        rolled_target = closed_form.copy()

        def roll_in(mobject, progress):
            spin = smooth(min(progress / 0.65, 1))
            growth = smooth(max((progress - 0.65) / 0.35, 0))
            mobject.become(rolled_target.copy())
            mobject.scale(0.18 + 0.82 * growth)
            mobject.rotate(-TAU * (1 - spin))
            mobject.shift(RIGHT * 0.8 * (1 - smooth(progress)))
            mobject.set_opacity(min(progress / 0.18, 1))

        self.play(
            UpdateFromAlphaFunc(closed_form, roll_in),
            run_time=1.8,
            rate_func=linear,
        )
        self.wait(2)
        self.play(
            Succession(
                FadeOut(
                    VGroup(coefficients, polynomial, highlights, closed_form[0]),
                    run_time=0.8,
                ),
                FadeIn(VGroup(expansion, limit[0]), run_time=1.6),
            ),
            ReplacementTransform(closed_form[1], limit[1]),
            run_time=2.4,
        )
        self.wait(5)
