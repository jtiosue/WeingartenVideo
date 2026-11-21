import re

from manim import (
    Brace,
    DOWN,
    GrowFromCenter,
    MathTex,
    ORIGIN,
    Scene,
    ShowIncreasingSubsets,
    VGroup,
    Write,
    config,
    linear,
)


SYMBOL_COLORS = {
    "k": "58C4DD",
    "r": "FC6255",
    "n": "83C167",
    r"\ell": "FFFF00",
    r"\Pi": "E377C2",
    "W": "9467BD",
    "U": "1F77B4",
    "f": "FF7F0E",
}
SYMBOL_PATTERN = re.compile(
    r"\\ell(?![A-Za-z])|\\Pi(?![A-Za-z])"
    r"|(?<![A-Za-z\\])(?:[knrWUf])(?=$|[^A-Za-z])"
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class DefiningTheProblem(Scene):
    def construct(self):
        config.tex_template.add_to_preamble(r"\usepackage{xcolor}")
        config.tex_template.add_to_preamble(r"\usepackage{mathtools}")

        projection = MathTex(
            color_symbols(r"\Pi_k=\operatorname{diag}("),
            r"1,\ldots,1",
            r",0,\ldots,0",
            color_symbols(r")\in\mathbb{R}^{n\times n}"),
            arg_separator="",
            font_size=60,
        )
        opening, ones, zeros, closing = projection
        ones_brace = Brace(ones, DOWN, buff=0.08)
        brace_label = MathTex(color_symbols(r"k\text{ ones}"), font_size=34)
        brace_label.next_to(ones_brace, DOWN, buff=0.08)
        projection_row = VGroup(projection, ones_brace, brace_label)

        definition_w = MathTex(
            color_symbols(r"W=\Pi_k U U^T \Pi_k \bar U \bar U^T \Pi_k"),
            font_size=60,
        )
        definition_f = MathTex(
            color_symbols(
                r"f_\ell(r)\coloneqq\lim_{n\to\infty}"
                r"\frac{1}{n}\int_{U\in\mathrm U(n)}"
                r"\text{Tr}(W^\ell)\,\mathrm d U"
            ),
            font_size=60,
        )
        ratio_definition = MathTex(color_symbols(r"(r=k/n)"), font_size=38)
        limiting_definition = VGroup(definition_f, ratio_definition).arrange(DOWN, buff=0.25)
        layout = VGroup(projection_row, definition_w, limiting_definition).arrange(DOWN, buff=0.55)
        layout.scale(
            min(0.8 * config.frame_width / layout.width, 0.8 * config.frame_height / layout.height)
        ).move_to(ORIGIN)

        self.play(Write(opening), run_time=0.8)
        self.play(Write(ones), run_time=2, rate_func=linear)
        self.play(Write(zeros), run_time=2, rate_func=linear)
        self.play(Write(closing), run_time=0.6)
        self.wait(3)
        self.play(GrowFromCenter(ones_brace), Write(brace_label), run_time=0.7)
        self.wait(5)
        self.play(Write(definition_w), run_time=1.5)
        self.wait(5)

        glyphs = VGroup(
            *sorted(
                definition_f.family_members_with_points(),
                key=lambda glyph: glyph.get_left()[0],
            )
        )
        self.play(
            ShowIncreasingSubsets(glyphs),
            run_time=4.5,
            rate_func=linear,
        )
        self.play(Write(ratio_definition), run_time=1)
        self.wait(4)
