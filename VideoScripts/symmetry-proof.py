import re

from manim import (
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    FadeIn,
    FadeOut,
    MathTex,
    Scene,
    SurroundingRectangle,
    Tex,
    Transform,
    VGroup,
    Write,
    config,
)


SYMBOL_COLORS = {
    "k": "58C4DD",
    "r": "FC6255",
    "n": "83C167",
    r"\Pi": "E377C2",
    "W": "9467BD",
    "U": "1F77B4",
    "f": "FF7F0E",
    "V": "D4A6FF",
    "g": "A6CEE3",
}
SYMBOL_PATTERN = re.compile(
    r"\\Pi(?![A-Za-z])|(?<![A-Za-z\\])[knrfWUVg](?![A-Za-z])"
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class SymmetryProof(Scene):
    def construct(self):
        self.camera.background_color = "#000000"
        template = config.tex_template.copy()
        template.add_to_preamble(r"\usepackage{xcolor}")

        def equation(*parts, font_size=36):
            return MathTex(
                *(color_symbols(part) for part in parts),
                tex_template=template,
                font_size=font_size,
                color="#FFFFFF",
            )

        def prose(tex, font_size=30):
            return Tex(
                color_symbols(tex),
                tex_template=template,
                font_size=font_size,
                color="#FFFFFF",
            )

        note = prose(r"For orthogonal $V$:")
        projection = equation(
            r"\Pi_{n-k}=V(\mathbb I-\Pi_k)V^T,\qquad V^\dagger=V^T"
        )
        definition = equation(
            r"f_1(r)=\lim_{n\to\infty,\;k/n\to r}"
            r"\frac{1}{n}\int_{\mathrm U(n)}\operatorname{Tr}(W)\,\mathrm d U"
        )
        integral = r"\textstyle\int_{\mathrm U(n)}"
        measure = r"\,\mathrm d U"
        p = r"(\mathbb I-\Pi_k)"
        trace_start = r"\operatorname{Tr}\bigl("
        trace_end = r"\bigr)"

        def trace_integral(expression):
            return integral + trace_start + expression + trace_end + measure

        lines = [
            equation(trace_integral(
                r"\Pi_{n-k}U U^T\Pi_{n-k}\bar U\bar U^T\Pi_{n-k}"
            )),
            equation("=" + trace_integral(
                rf"V{p}V^\dagger U U^T V{p}V^\dagger"
                rf"\bar U\bar U^T V{p}V^\dagger"
            )),
            equation("=" + trace_integral(
                rf"{p}V^\dagger U U^T V{p}V^\dagger\bar U\bar U^T V{p}"
            )),
            equation(
                "=" + integral + trace_start + p,
                r"\;(V^T U)\;",
                r"\;(V^T U)^T\;",
                p,
                r"\;(V^T\bar U)\;",
                r"\;(V^T\bar U)^T\;",
                p + trace_end + measure,
            ),
            equation("=" + trace_integral(
                rf"{p}U U^T{p}\bar U\bar U^T{p}"
            )),
            equation("=" + trace_integral(
                rf"{p}U U^T{p}\bar U\bar U^T"
            )),
            equation("=" + trace_integral(
                r"U U^T\bar U\bar U^T-\Pi_k U U^T\bar U\bar U^T"
                r"-U U^T\Pi_k\bar U\bar U^T"
                r"+\Pi_k U U^T\Pi_k\bar U\bar U^T"
            )),
            equation("=" + trace_integral(
                r"\mathbb I-\Pi_k-U U^T\Pi_k\bar U\bar U^T"
                r"+\Pi_k U U^T\Pi_k\bar U\bar U^T"
            )),
            equation("=" + trace_integral(
                r"\mathbb I-\Pi_k-\Pi_k\bar U\bar U^T U U^T"
                r"+\Pi_k U U^T\Pi_k\bar U\bar U^T"
            )),
            equation("=" + trace_integral(
                r"\mathbb I-\Pi_k-\Pi_k+\Pi_k U U^T\Pi_k\bar U\bar U^T"
            )),
            equation(
                r"=n-2k+" + integral + r"\operatorname{Tr}(W)" + measure
            ),
        ]
        limiting_note = prose(r"Divide by $n$ and take $k/n\to r$:")
        limiting_identity = equation(r"f_1(1-r)=1-2r+f_1(r)")
        result = equation(r"f_1(r)-f_1(1-r)=2r-1", font_size=40)

        introduction = VGroup(note, projection).arrange(RIGHT, buff=0.3)
        limiting_row = VGroup(limiting_note, limiting_identity).arrange(
            RIGHT, buff=0.3
        )
        proof = VGroup(
            introduction, definition, *lines, limiting_row, result,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        proof.scale(
            min(
                0.78 * config.frame_width / proof.width,
                0.8 * config.frame_height / proof.height,
            )
        ).move_to(ORIGIN)

        self.play(Write(note), run_time=0.7)
        self.wait(0.5)
        self.play(Write(projection), run_time=0.8)
        self.wait(0.5)
        self.play(Write(definition), run_time=1)
        for line in lines:
            self.wait(0.5)
            self.play(Write(line), run_time=0.7)
        self.play(Write(limiting_note), run_time=0.6)
        self.wait(0.5)
        self.play(Write(limiting_identity), run_time=0.7)
        self.wait(0.5)
        self.play(Write(result), run_time=0.7)
        self.wait(1.5)

        retained = VGroup(lines[3], lines[4])
        highlighted_terms = [lines[3][index] for index in (1, 2, 4, 5)]
        boxes = VGroup(
            *(
                SurroundingRectangle(
                    term.copy().scale(1.06),
                    color="#D4A6FF",
                    buff=0.035,
                    stroke_width=1.5,
                    fill_color="#D4A6FF",
                    fill_opacity=0.1,
                ).set_z_index(-1)
                for term in highlighted_terms
            )
        )
        self.play(
            *(term.animate.scale(1.06) for term in highlighted_terms),
            FadeIn(boxes),
            run_time=0.7,
        )
        focused = VGroup(retained, boxes)
        target = focused.copy()
        leading_equals = min(
            target[0][0][0].family_members_with_points(),
            key=lambda glyph: glyph.get_left()[0],
        )
        leading_equals.set_opacity(0)
        target.scale(0.78 * config.frame_width / target.width)
        target.move_to([0, 1.15, 0])
        other_lines = [item for item in proof if item not in (lines[3], lines[4])]
        self.play(
            *(FadeOut(item) for item in other_lines),
            Transform(focused, target),
            run_time=1.2,
        )
        self.wait(2)

        haar_identity = equation(
            integral + r"g(V U)" + measure,
            "=" + integral + r"g(U)" + measure,
            font_size=46,
        )
        haar_measure = equation(
            r"\mathrm d U=\text{Haar measure}",
            font_size=38,
        )
        haar = VGroup(haar_identity, haar_measure).arrange(DOWN, buff=0.4)
        haar.scale(min(1, 0.8 * config.frame_width / haar.width))
        haar.next_to(target, DOWN, buff=0.65)
        self.play(Write(haar_identity), run_time=1.4)
        self.play(Write(haar_measure), run_time=0.8)
        self.wait(4)
