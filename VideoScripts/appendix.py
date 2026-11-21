import re

from manim import DOWN, UP, Text, MathTex, Scene, Tex, VGroup, Write, config


SYMBOL_COLORS = {
    "k": "58C4DD",
    r"\ell": "FFFF00",
    r"\Pi": "E377C2",
    "W": "9467BD",
    "U": "1F77B4",
    r"\lambda": "FF9DA7",
}
SYMBOL_PATTERN = re.compile(
    r"\\ell(?![A-Za-z])|\\Pi(?![A-Za-z])|\\lambda(?![A-Za-z])"
    r"|(?<![A-Za-z\\])[kWU](?![A-Za-z])"
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class Appendix(Scene):
    def construct(self):
        self.camera.background_color = "#000000"
        template = config.tex_template.copy()
        template.add_to_preamble(r"\usepackage{xcolor}")

        def mathematical_text(tex, font_size=42, prose=False):
            constructor = Tex if prose else MathTex
            result = constructor(
                color_symbols(tex),
                tex_template=template,
                font_size=font_size,
                color="#FFFFFF",
            )
            result.scale(min(1, 0.8 * config.frame_width / result.width))
            return result

        title = Text(
            "APPENDIX",
            font="DejaVu Sans",
            weight="BOLD",
            font_size=104,
            color="#FFFFFF",
        )
        title.scale(min(1, 0.8 * config.frame_width / title.width))
        header = title.copy().scale(0.48)
        header.to_edge(UP, buff=0.1 * config.frame_height)

        coe = mathematical_text(r"U U^T\sim\text{COE}", font_size=62)
        block = mathematical_text(
            r"$\Pi_k U U^T\Pi_k$ is a $k$ by $k$ block of a COE matrix.",
            prose=True,
        )
        trace = mathematical_text(
            r"\mathrm{Tr}(W^\ell)"
            r"=\mathrm{Tr}\left("
            r"(\Pi_k U U^T\Pi_k\bar U\bar U^T\Pi_k)^\ell"
            r"\right)"
            r"=\sum_{i=1}^{k}\lambda_i^{2\ell}",
            font_size=44,
        )
        caption = mathematical_text(
            r"$\lambda_i$ are the singular values of a subblock of a COE matrix.",
            prose=True,
        )
        content = VGroup(coe, block, trace, caption).arrange(DOWN, buff=0.6)
        content.scale(
            min(1, 0.61 * config.frame_height / content.height)
        ).move_to([0, -0.35, 0])

        self.add(title)
        self.wait(1)
        self.play(
            title.animate.scale(0.48).move_to(header),
            run_time=0.6,
        )
        self.play(Write(coe), run_time=1.2)
        self.wait(2)
        self.play(Write(block), run_time=1.6)
        self.wait(2)
        self.play(Write(trace), run_time=2.2)
        self.play(Write(caption), run_time=1.6)
        self.wait(5)
