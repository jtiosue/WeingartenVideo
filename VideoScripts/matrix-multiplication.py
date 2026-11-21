import re

from manim import DOWN, LEFT, RIGHT, UP, FadeIn, MathTex, Scene, VGroup, Write, config


SYMBOL_COLORS = {
    "k": "58C4DD",
    "n": "83C167",
    r"\Pi": "E377C2",
    "A": "BCBD22",
    "C": "8CBEED",
}
SYMBOL_PATTERN = re.compile(
    r"\\Pi(?![A-Za-z])|(?<![A-Za-z\\])[knAC](?![A-Za-z])"
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class MatrixMultiplication(Scene):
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
            r"\Pi_k=\operatorname{diag}"
            r"(\underbrace{1,\ldots,1}_{k\text{ ones}},0,\ldots,0)"
            r"\in\mathbb{R}^{n\times n}",
            font_size=30,
        )
        reminder.to_edge(RIGHT, buff=0.1 * config.frame_width)
        reminder.to_edge(UP, buff=0.1 * config.frame_height)

        definition = equation(r"C=\Pi_k A")
        entries = equation(r"C_{ab}=\sum_{c=1}^{n}(\Pi_k)_{ac}A_{cb}")
        product_row = VGroup(definition, entries).arrange(RIGHT, buff=0.85)

        trace = equation(
            r"\operatorname{Tr}(C)",
            r"=\sum_a C_{aa}",
            r"=\sum_{a,c=1}^{n}(\Pi_k)_{ac}A_{ca}",
        )
        reduction = equation(
            r"=\sum_{a=1}^{n}(\Pi_k)_{aa}A_{aa}",
            r"=\sum_{a=1}^{k}A_{aa}",
        )
        derivation = VGroup(product_row, trace, reduction).arrange(
            DOWN, aligned_edge=LEFT, buff=0.4
        )
        reduction.shift(RIGHT * (trace[1].get_left()[0] - reduction.get_left()[0]))
        derivation.scale(min(1, 0.8 * config.frame_width / derivation.width))
        derivation.to_edge(LEFT, buff=0.1 * config.frame_width)
        derivation.next_to(reminder, DOWN, buff=0.6, aligned_edge=LEFT)
        derivation.to_edge(LEFT, buff=0.1 * config.frame_width)

        self.play(FadeIn(reminder), run_time=0.7)
        self.wait(1)
        self.play(Write(definition), run_time=0.7)
        self.wait(1)
        self.play(Write(entries), run_time=1)
        self.wait(1)
        self.play(Write(trace[0]), run_time=0.6)
        for equality in [*trace[1:], *reduction]:
            self.wait(1)
            self.play(Write(equality), run_time=0.8)
        self.wait(3)
