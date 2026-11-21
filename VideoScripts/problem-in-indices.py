import re

from manim import (
    DOWN,
    LEFT,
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
    "n": "83C167",
    r"\ell": "FFFF00",
    r"\delta": "5CD0B3",
    r"\Pi": "E377C2",
    "W": "9467BD",
    "U": "1F77B4",
}
SYMBOL_PATTERN = re.compile(
    r"\\ell(?![A-Za-z])|\\delta(?![A-Za-z])|\\Pi(?![A-Za-z])"
    r"|(?<![A-Za-z\\])[knWU](?![A-Za-z])"
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class ProblemInIndices(Scene):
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

        reminder = equation(
            r"W=\Pi_k U U^T\Pi_k\bar U\bar U^T\Pi_k",
            font_size=30,
        )
        reminder.to_edge(RIGHT, buff=0.1 * config.frame_width)
        reminder.to_edge(UP, buff=0.1 * config.frame_height)

        sums = equation(
            r"\int_{U\in\mathrm U(n)}\operatorname{Tr}(W^\ell)\,\mathrm d U"
            r"\;=\;",
            r"\sum_{i_1,\dots,i_{2\ell}=1}^{k}",
            r"\sum_{i_1',\dots,i_{2\ell}'=1}^{k}",
            r"\quad\sum_{j_1,\dots,j_{2\ell}=1}^{n}",
            r"\sum_{j_1',\dots,j_{2\ell}'=1}^{n}",
        )
        i_deltas = equation(
            r"\delta_{i_{2\ell}',i_1}\delta_{i_1',i_2}"
            r"\delta_{i_2',i_3}\delta_{i_3',i_4}"
            r"\dots\delta_{i_{2\ell-1}',i_{2\ell}}"
        )
        j_deltas = equation(
            r"\times\delta_{j_1,j_2}\delta_{j_1',j_2'}"
            r"\delta_{j_3,j_4}\delta_{j_3',j_4'}"
            r"\dots\delta_{j_{2\ell-1},j_{2\ell}}"
            r"\delta_{j_{2\ell-1}',j_{2\ell}'}"
        )
        integral = equation(
            r"\times\int_{U\in\mathrm U(n)}"
            r"U_{i_1,j_1}\dots U_{i_{2\ell},j_{2\ell}}"
            r"\bar U_{i_1',j_1'}\dots"
            r"\bar U_{i_{2\ell}',j_{2\ell}'}\,\mathrm d U"
        )
        lines = [sums, i_deltas, j_deltas, integral]
        content = VGroup(*lines).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        indent = sums[1].get_left()[0] - sums.get_left()[0] + 0.3
        for line in lines[1:]:
            line.shift(RIGHT * indent)
        content.scale(
            min(
                0.8 * config.frame_width / content.width,
                4.9 / content.height,
            )
        )
        content.to_edge(LEFT, buff=0.1 * config.frame_width)
        content.next_to(reminder, DOWN, buff=0.75)
        content.to_edge(LEFT, buff=0.1 * config.frame_width)

        k_sums = VGroup(sums[1], sums[2])
        highlight = SurroundingRectangle(
            k_sums.copy().scale(1.08),
            buff=0.12,
            color="#58C4DD",
            stroke_width=2,
            fill_color="#58C4DD",
            fill_opacity=0.08,
        ).set_z_index(-1)
        integral_highlight = SurroundingRectangle(
            integral,
            buff=0.12,
            color="#58C4DD",
            stroke_width=2,
            fill_color="#58C4DD",
            fill_opacity=0.08,
        ).set_z_index(-1)

        self.play(FadeIn(reminder), run_time=0.7)
        self.wait(0.5)
        for line, duration in zip(lines, [2.4, 1.8, 2.2, 2.6]):
            self.play(Write(line), run_time=duration)
        self.wait(2)
        self.play(k_sums.animate.scale(1.08), FadeIn(highlight), run_time=0.8)
        self.wait(2)
        self.play(
            k_sums.animate.scale(1 / 1.08),
            FadeOut(highlight),
            FadeIn(integral_highlight),
            run_time=0.8,
        )
        self.wait(3)
