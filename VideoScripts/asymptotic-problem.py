import re

from manim import (
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    UP,
    FadeIn,
    FadeOut,
    MathTex,
    Scene,
    SurroundingRectangle,
    VGroup,
    Write,
    config,
)


SYMBOL_COLORS = {
    "k": "58C4DD",
    "r": "FC6255",
    "n": "83C167",
    r"\ell": "FFFF00",
    r"\operatorname{Wg}": "C99CFF",
    "C": "FFAD66",
    r"\delta": "5CD0B3",
    r"\Pi": "E377C2",
    "W": "9467BD",
    "U": "1F77B4",
}
SYMBOL_PATTERN = re.compile(
    r"\\operatorname\{Wg\}|\\ell(?![A-Za-z])|\\delta(?![A-Za-z])"
    r"|\\Pi(?![A-Za-z])|(?<![A-Za-z\\])[krnCWU](?![A-Za-z])"
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


def colored_glyphs(mobject, *colors):
    return VGroup(
        *(
            glyph
            for glyph in mobject.family_members_with_points()
            if glyph.get_fill_color().to_hex().upper() in colors
        )
    )


class AsymptoticProblem(Scene):
    def construct(self):
        self.camera.background_color = "#000000"
        template = config.tex_template.copy()
        template.add_to_preamble(r"\usepackage{xcolor}")

        def equation(*parts, font_size=44):
            return MathTex(
                *(color_symbols(part) for part in parts),
                tex_template=template,
                font_size=font_size,
                color="#FFFFFF",
            )

        delta_definition = equation(
            r"\delta_{ij}=\begin{cases}"
            r"1&\text{if }i=j\\0&\text{otherwise}"
            r"\end{cases}",
            font_size=27,
        )
        delta_definition.to_edge(RIGHT, buff=0.1 * config.frame_width)
        delta_definition.to_edge(UP, buff=0.1 * config.frame_height)
        ratio_definition = equation(r"r=k/n", font_size=27)
        ratio_definition.next_to(delta_definition, LEFT, buff=0.55)

        sums = equation(
            r"\int_{U\in\mathrm U(n)}\operatorname{Tr}(W^\ell)\,\mathrm d U"
            r"\;\sim\;",
            r"\sum_{i_1,\dots,i_{2\ell}=1}^{k}",
            r"\sum_{i_1',\dots,i_{2\ell}'=1}^{k}",
            r"\sum_{j_1,\dots,j_{2\ell}=1}^{n}",
            r"\sum_{j_1',\dots,j_{2\ell}'=1}^{n}",
        )
        permutations = equation(
            r"\sum_{\sigma,\tau\in S_{2\ell}}"
            r"\operatorname{Wg}(\sigma\tau^{-1},n)"
        )
        delta_lines = [
            equation(
                r"\times\delta_{i_{2\ell}',i_1}\delta_{i_1',i_2}"
                r"\delta_{i_2',i_3}\dots\delta_{i_{2\ell-1}',i_{2\ell}}"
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
        wg_definition = equation(
            r"\operatorname{Wg}(\sigma,n)\;\sim\;",
            r"\frac{1}{n^{q+|\sigma|}}",
            r"\quad\prod_i(-1)^{|c_i^{(\sigma)}|-1}C_{|c_i^{(\sigma)}|-1}",
        )
        expansion = VGroup(sums, permutations, *delta_lines).arrange(
            DOWN, aligned_edge=LEFT, buff=0.24
        )
        indent = sums[1].get_left()[0] - sums.get_left()[0] + 0.1
        for line in [permutations, *delta_lines]:
            line.shift(RIGHT * indent)
        wg_definition.next_to(expansion, DOWN, buff=0.46, aligned_edge=LEFT)
        content = VGroup(expansion, wg_definition)
        content.scale(
            min(
                0.78 * config.frame_width / content.width,
                5.0 / content.height,
            )
        )
        content.to_edge(LEFT, buff=0.1 * config.frame_width)
        content.to_edge(DOWN, buff=0.1 * config.frame_height)

        deltas = colored_glyphs(VGroup(*delta_lines), "#5CD0B3")
        dimension_symbols = VGroup(
            *colored_glyphs(VGroup(*sums[1:]), "#58C4DD", "#83C167"),
            *colored_glyphs(permutations, "#83C167"),
            *colored_glyphs(wg_definition[0], "#83C167"),
        )
        dimension_targets = [wg_definition[1], *dimension_symbols]

        def highlights(targets, color, scale, buff):
            return VGroup(
                *(
                    SurroundingRectangle(
                        target.copy().scale(scale),
                        buff=buff,
                        color=color,
                        stroke_width=1.5,
                        fill_color=color,
                        fill_opacity=0.12,
                    ).set_z_index(-1)
                    for target in targets
                )
            )

        delta_highlights = highlights(deltas, "#5CD0B3", 1.16, 0.025)
        dimension_highlights = highlights(
            dimension_targets, "#FFAD66", 1.12, 0.045
        )

        bound = VGroup(
            equation(
                r"\operatorname{Tr}\left("
                r"(\Pi U U^T\Pi\bar U\bar U^T\Pi)^\ell\right)"
                r"\leq\operatorname{Tr}\left((U U^T\bar U\bar U^T)^\ell\right)",
                font_size=44,
            ),
            equation(r"=\operatorname{Tr}(\mathbb I)=n", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        bound.scale(min(1, 0.72 * config.frame_width / bound.width))
        bound.move_to(ORIGIN).shift(DOWN * 0.4)
        bound.set_z_index(11)
        panel = SurroundingRectangle(
            bound,
            buff=0.35,
            color="#FFAD66",
            stroke_width=2,
            fill_color="#000000",
            fill_opacity=0.98,
        ).set_z_index(10)

        self.play(Write(sums), run_time=2.2)
        self.play(Write(permutations), run_time=1.4)
        for line in delta_lines:
            self.play(Write(line), run_time=1)
        self.play(Write(wg_definition), run_time=1.8)
        self.wait(2)
        self.play(
            *(delta.animate.scale(1.16) for delta in deltas),
            FadeIn(delta_highlights),
            FadeIn(delta_definition),
            FadeIn(ratio_definition),
            run_time=0.8,
        )
        self.wait(2)
        self.play(
            *(target.animate.scale(1.12) for target in dimension_targets),
            FadeIn(dimension_highlights),
            run_time=0.8,
        )
        self.wait(2)
        self.play(FadeIn(panel), run_time=0.35)
        self.play(Write(bound[0]), run_time=1.2)
        self.play(Write(bound[1]), run_time=0.6)
        self.wait(2)
        self.play(FadeOut(bound), FadeOut(panel), run_time=0.4)
        self.wait(3)
