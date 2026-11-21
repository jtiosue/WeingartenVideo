import re

from manim import MathTex, Scene, Write, config


SYMBOL_COLORS = {
    "r": "FC6255",
    r"\ell": "FFFF00",
    "f": "FF7F0E",
}
SYMBOL_PATTERN = re.compile(
    r"\\ell(?![A-Za-z])|(?<![A-Za-z\\])[rf](?![A-Za-z])"
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class Symmetry(Scene):
    def construct(self):
        self.camera.background_color = "#000000"
        template = config.tex_template.copy()
        template.add_to_preamble(r"\usepackage{xcolor}")

        equation = MathTex(
            color_symbols(r"f_\ell(r)-f_\ell(1-r)=2r-1"),
            tex_template=template,
            font_size=96,
            color="#FFFFFF",
        )
        equation.scale_to_fit_width(0.8 * config.frame_width)
        equation.move_to([0, 0, 0])

        self.play(Write(equation), run_time=2)
        self.wait(4)
