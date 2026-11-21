import re

from manim import DOWN, LEFT, RIGHT, MathTex, Scene, Tex, Transform, VGroup, Write, config


SYMBOL_COLORS = {
    "r": "FC6255",
    r"\ell": "FFFF00",
    "f": "FF7F0E",
    r"\alpha": "E6B4A8",
}
SYMBOL_PATTERN = re.compile(
    r"\\ell(?![A-Za-z])|\\alpha(?![A-Za-z])"
    r"|(?<![A-Za-z\\])[rf](?![A-Za-z])"
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class ExpandPolynomialEquations(Scene):
    def construct(self):
        self.camera.background_color = "#000000"
        template = config.tex_template.copy()
        template.add_to_preamble(r"\usepackage{xcolor}")

        def equation(*parts):
            return MathTex(
                *(color_symbols(part) for part in parts),
                tex_template=template,
                font_size=42,
                color="#FFFFFF",
            )

        first = equation(r"2r-1", "=", r"f_\ell(r)-f_\ell(1-r)")
        lines = [
            first,
            equation(
                "=",
                r"\sum_{d=\ell+1}^{2\ell}\alpha_d^{(\ell)}"
                r"\left(r^d-(1-r)^d\right)",
            ),
            equation(
                "=",
                r"\sum_{d=\ell+1}^{2\ell}\alpha_d^{(\ell)}r^d"
                r"-\sum_{d=\ell+1}^{2\ell}\alpha_d^{(\ell)}"
                r"\sum_{j=0}^d\binom{d}{j}(-r)^j",
            ),
            equation("=", r"\dots"),
        ]
        derivation = VGroup(*lines).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        equals_x = first[1].get_left()[0]
        for line in lines[1:]:
            line.shift(RIGHT * (equals_x - line[0].get_left()[0]))

        heading = Tex(
            color_symbols(r"Equating the degrees in $r$:"),
            tex_template=template,
            font_size=42,
            color="#FFFFFF",
        )
        identities = [
            equation(r"1.\quad", r"1=\sum_{j=\ell+1}^{2\ell}\alpha_j^{(\ell)}"),
            equation(r"2.\quad", r"2=\sum_{j=\ell+1}^{2\ell}j\alpha_j^{(\ell)}"),
            equation(
                r"3.\quad",
                r"\text{For }2\leq d\leq\ell,\quad"
                r"0=\sum_{j=\ell+1}^{2\ell}\binom{j}{d}\alpha_j^{(\ell)}",
            ),
            equation(
                r"4.\quad",
                r"\text{For }\ell+1\leq d\leq2\ell,\quad"
                r"\alpha_d^{(\ell)}=(-1)^d"
                r"\sum_{j=d}^{2\ell}\binom{j}{d}\alpha_j^{(\ell)}",
            ),
        ]
        conditions = VGroup(*identities).arrange(
            DOWN, aligned_edge=LEFT, buff=0.22
        )
        conclusion = VGroup(heading, conditions).arrange(
            DOWN, aligned_edge=LEFT, buff=0.25
        )
        content = VGroup(derivation, conclusion).arrange(
            DOWN, aligned_edge=LEFT, buff=0.45
        )
        content.scale(
            min(
                1,
                0.8 * config.frame_width / content.width,
                0.8 * config.frame_height / content.height,
            )
        ).move_to([0, 0, 0])
        retained_derivation = derivation.copy()
        derivation.scale(
            min(
                0.8 * config.frame_width / derivation.width,
                0.8 * config.frame_height / derivation.height,
            )
        ).move_to([0, 0, 0])

        self.play(Write(first[0]), run_time=0.6)
        self.wait(1)
        self.play(Write(VGroup(*first[1:])), run_time=1)
        for line, duration in zip(lines[1:], [1.2, 1.6, 0.5]):
            self.wait(1)
            self.play(Write(line), run_time=duration)
        self.wait(1)
        self.play(Transform(derivation, retained_derivation), run_time=0.8)
        self.play(Write(heading), run_time=0.8)
        for identity in identities:
            self.wait(1)
            self.play(Write(identity), run_time=1.2)
        self.wait(4)
