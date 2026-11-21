import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from manim import (
    DOWN, LEFT, RIGHT, FadeIn, ImageMobject, MathTex, Scene,
    ShowIncreasingSubsets, Tex, VGroup, config, linear,
)


SYMBOL_COLORS = {
    "k": "58C4DD",
    "r": "FC6255",
    "n": "83C167",
    r"\ell": "FFFF00",
    r"\operatorname{Wg}": "C99CFF",
    "C": "FFAD66",
    r"\delta": "5CD0B3",
}
SYMBOL_PATTERN = re.compile(
    r"\\operatorname\{Wg\}|\\ell(?![A-Za-z])|\\delta(?![A-Za-z])"
    r"|(?<![A-Za-z\\])[knrC](?![A-Za-z])"
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class CrazyFormula(Scene):
    def construct(self):
        config.tex_template.add_to_preamble(r"\usepackage{xcolor}")
        lines = [
            Tex(color_symbols(
                r"Asymptotically in $n\to\infty$, for all "
                r"$k=r n\in\{1,\dots,n\}$,"
            )),
            Tex(color_symbols(r"and for all $\ell\in\mathbb{N}$, compute")),
            MathTex(color_symbols(
                r"\sum_{i_1,\dots,i_{2\ell}=1}^k"
                r"\sum_{i_1',\dots,i_{2\ell}'=1}^k"
                r"\sum_{j_1,\dots,j_{2\ell}=1}^n"
                r"\sum_{j_1',\dots,j_{2\ell}'=1}^n"
                r"\sum_{\sigma,\tau\in S_{2\ell}}"
                r"\operatorname{Wg}(\sigma\tau^{-1},n)"
            )),
            MathTex(color_symbols(
                r"\times\delta_{i_{2\ell}',i_1}"
                r"\delta_{i_1',i_2}\delta_{i_2',i_3}"
                r"\dots\delta_{i_{2\ell-1}',i_{2\ell}}"
            )),
            MathTex(color_symbols(
                r"\times\delta_{j_1,j_2}\delta_{j_1',j_2'}"
                r"\dots\delta_{j_{2\ell-1},j_{2\ell}}"
                r"\delta_{j_{2\ell-1}',j_{2\ell}'}"
            )),
            MathTex(color_symbols(
                r"\times\delta_{i_1,i_{\sigma(1)}'}"
                r"\dots\delta_{i_{2\ell},i_{\sigma(2\ell)}'}"
            )),
            MathTex(color_symbols(
                r"\times\delta_{j_1,j_{\tau(1)}'}"
                r"\dots\delta_{j_{2\ell},j_{\tau(2\ell)}'}"
            )),
            Tex(color_symbols(r"where $S_{2\ell}$ denotes permutations,")),
            MathTex(color_symbols(
                r"\operatorname{Wg}(\sigma,n)="
                r"\frac{1}{n^{q+|\sigma|}}"
                r"\prod_i(-1)^{|c_i^{(\sigma)}|-1}"
                r"C_{|c_i^{(\sigma)}|-1},"
            )),
            Tex(color_symbols(
                r"$C_i$ is the $i^{\rm th}$ Catalan number, and "
                r"$c_i^{(\sigma)}$"
            )),
            Tex(r"is the cyclic decomposition of the permutation $\sigma$."),
        ]

        content = VGroup(*lines).arrange(DOWN, aligned_edge=LEFT, buff=0.11)
        for line in lines[3:7]:
            line.shift(RIGHT * 0.65)
        content.scale(
            min(0.8 * config.frame_width / content.width,
                0.8 * config.frame_height / content.height)
        )
        content.move_to([0, 0, 0])

        characters = VGroup(
            *(
                glyph
                for line in lines
                for glyph in sorted(
                    line.family_members_with_points(), key=lambda item: item.get_left()[0]
                )
            )
        )
        self.play(ShowIncreasingSubsets(characters), run_time=4.8, rate_func=linear)
        self.wait(0.2)
        self.wait(1)

        font_path = subprocess.run(
            ["fc-match", "-f", "%{file}", "Noto Color Emoji"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout
        font = ImageFont.truetype(font_path, 109)
        emoji = "\U0001f628"
        left, top, right, bottom = font.getbbox(emoji)
        image = Image.new("RGBA", (right - left, bottom - top), (0, 0, 0, 0))
        ImageDraw.Draw(image).text(
            (-left, -top), emoji, font=font, embedded_color=True
        )
        scared_face = ImageMobject(np.asarray(image)).scale_to_fit_height(2.1)
        scared_face.move_to([3.7, -0.2, 0])
        self.play(FadeIn(scared_face), run_time=0.5)
        self.wait(1)
