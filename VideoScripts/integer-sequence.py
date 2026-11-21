import re

from manim import (
    DOWN,
    LEFT,
    UP,
    Create,
    FadeIn,
    FadeOut,
    LaggedStart,
    MathTex,
    Scene,
    SurroundingRectangle,
    TransformFromCopy,
    VGroup,
    Write,
    config,
)


SYMBOL_COLORS = {"r": "FC6255", "f": "FF7F0E"}
SYMBOL_PATTERN = re.compile(r"(?<![A-Za-z\\])[rf](?![A-Za-z])")
COEFFICIENT_ROWS = (
    (1,),
    (2, -1),
    (5, -6, 2),
    (14, -28, 20, -5),
    (42, -120, 135, -70, 14),
    (132, -495, 770, -616, 252, -42),
    (429, -2002, 4004, -4368, 2730, -924, 132),
)


def color_symbols(tex):
    return SYMBOL_PATTERN.sub(
        lambda match: r"{\textcolor[HTML]{" + SYMBOL_COLORS[match.group()] + "}{"
        + match.group() + "}}",
        tex,
    )


class IntegerSequence(Scene):
    def construct(self):
        self.camera.background_color = "#000000"
        template = config.tex_template.copy()
        template.add_to_preamble(r"\usepackage{xcolor}")

        def equation(*parts):
            return MathTex(
                *parts,
                tex_template=template,
                font_size=44,
                color="#FFFFFF",
            )

        rows = []
        coefficients = []
        implicit_units = {}
        for order, values in enumerate(COEFFICIENT_ROWS, start=1):
            parts = [color_symbols(rf"f_{order}(r)"), "="]
            coefficient_indices = []
            for degree, value in reversed(list(enumerate(values, start=order + 1))):
                if coefficient_indices and value > 0:
                    parts.append("+")
                coefficient_indices.append(len(parts))
                parts.extend([str(value), color_symbols(rf"r^{{{degree}}}")])
            row = equation(*parts)
            row_coefficients = [row[index] for index in reversed(coefficient_indices)]
            for value, coefficient in zip(values, row_coefficients):
                if abs(value) == 1:
                    implicit_units[id(coefficient)] = coefficient[-1]
                    coefficient[-1].set_opacity(0)
            rows.append(row)
            coefficients.extend(row_coefficients)

        polynomials = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        polynomials.scale(
            min(
                1,
                (0.8 * config.frame_width - 0.16) / polynomials.width,
                0.6 * config.frame_height / polynomials.height,
            )
        )
        polynomials.to_edge(UP, buff=0.1 * config.frame_height + 0.08)

        sequence_parts = []
        for value in (value for values in COEFFICIENT_ROWS for value in values):
            if sequence_parts:
                sequence_parts.append(r",\,")
            sequence_parts.append(str(value))
        sequence = equation(*sequence_parts)
        sequence.scale_to_fit_width(0.8 * config.frame_width)
        sequence.move_to([0, -0.3 * config.frame_height, 0])
        sequence_numbers = list(sequence[::2])
        sequence_commas = VGroup(*sequence[1::2])

        for index, row in enumerate(rows):
            if index:
                self.wait(0.5)
            self.play(Write(row), run_time=0.9)
        self.wait(2)

        highlights = VGroup()
        for index, coefficient in enumerate(coefficients):
            if index:
                self.wait(0.5)
            box = SurroundingRectangle(
                coefficient,
                buff=0.035,
                color="#E6B4A8",
                stroke_width=1.5,
                fill_color="#E6B4A8",
                fill_opacity=0.16,
            ).set_z_index(-1)
            highlights.add(box)
            animations = [Create(box)]
            if id(coefficient) in implicit_units:
                digit = implicit_units[id(coefficient)]
                digit.set_opacity(1)
                animations.append(FadeIn(digit))
            self.play(*animations, run_time=0.25)
        self.wait(1)

        self.play(
            LaggedStart(
                *(
                    TransformFromCopy(coefficient, target)
                    for coefficient, target in zip(coefficients, sequence_numbers)
                ),
                lag_ratio=0.06,
            ),
            FadeIn(sequence_commas),
            FadeOut(highlights),
            run_time=3.5,
        )
        self.wait(4)
