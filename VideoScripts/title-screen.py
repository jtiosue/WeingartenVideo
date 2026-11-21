from manim import (
    BLUE,
    BOLD,
    DOWN,
    GREEN,
    ITALIC,
    RED,
    Create,
    FadeIn,
    LaggedStart,
    Line,
    Scene,
    Text,
    VGroup,
    Write,
    config,
    linear,
)
from manim.utils.rate_functions import ease_out_back


class TitleScreen(Scene):
    def construct(self):
        labels = ["This", "is", "the", "craziest", "equation"]
        first_row = Text(
            "This is the craziest equation",
            font="DejaVu Sans",
            weight=BOLD,
            font_size=64,
            t2s={"craziest": ITALIC},
            t2c={"craziest": BLUE, "equation": GREEN},
            disable_ligatures=True,
        )
        second_row = Text(
            "I have ever been a part of",
            font="DejaVu Sans",
            weight=BOLD,
            font_size=64,
        )
        words = []
        offset = 0
        for label in labels:
            words.append(first_row[offset:offset + len(label)])
            offset += len(label) + 1
        thing = Text("thing?", font="DejaVu Sans", weight=BOLD, color=RED, font_size=64)
        thing.next_to(words[4], DOWN, buff=0.18)
        second_row.next_to(first_row, DOWN, buff=1.3)
        layout = VGroup(first_row, second_row, thing)
        layout.scale(
            min(0.8 * config.frame_width / layout.width, 0.8 * config.frame_height / layout.height)
        )
        layout.move_to([0, 0, 0])

        reveals = [
            FadeIn(word) if label == "craziest" else FadeIn(word, scale=0.65, rate_func=ease_out_back)
            for label, word in zip(labels, words)
        ]
        self.play(LaggedStart(*reveals, lag_ratio=1), run_time=1.8, rate_func=linear)
        self.play(FadeIn(second_row), run_time=1.2, rate_func=linear)
        self.wait(1)

        equation = words[4]
        strike = Line(equation.get_left(), equation.get_right(), color=RED, stroke_width=8)
        self.play(Create(strike), run_time=0.45)
        self.play(Write(thing), run_time=0.6)
        self.wait(2)
