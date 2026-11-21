---
name: manim
description: Create or edit videos with Manim, whether the user provides a prompt directly or points to VideoPrompts/. Also use for requests to change a video's colors or color scheme, together with the manim-colors skill.
---

# Creating videos with Manim

Use Manim Community Edition to create, render, and check the requested video. Work from the repository root and use its `.venv` for every Python, Manim, and Python package installation command.

## Shared colors

Before creating or editing any video, load the `manim-colors` skill at
`.github/skills/manim-colors/SKILL.md` and follow its self-contained registry.
Use its exact symbol colors throughout the video, including animations.

For every new video, inspect the existing Python sources in `VideoScripts/`
before assigning parameter colors. Reuse established assignments; for genuinely
new parameters, choose distinct colors and persist their meanings and exact hex
values in the `manim-colors` registry before completing the video.

On any user request to change colors or the color scheme, invoke `manim-colors`
even if no new video is requested. Ask whether to update the shared registry for
future videos or apply a video-only override, unless the user already explicitly
answered that question. Keep this palette in the color skill rather than
duplicating it here.

## Prompt and filenames

1. If the user points to a file in `VideoPrompts/`, read it and use its filename stem for the video and script. Preserve the prompt file.
2. If the user supplies a prompt directly, create `VideoPrompts/<stem>.md` recording the user's request and relevant agreed details before writing the script. Pick a descriptive filename stem consistent with existing prompts; if there is no existing convention, use lowercase words separated by underscores. Do not silently overwrite an existing prompt.
3. Write the Manim script to `VideoScripts/<stem>.py` and the finished video to `VideoFiles/<stem>.mp4`, using the exact same stem as the prompt. If an output already exists, avoid overwriting it unless the user requested an update; choose a different stem or clarify as appropriate.
4. Ask the user for clarification when an ambiguity materially affects the video's content or design. Otherwise, make reasonable choices consistent with the prompt.

## Build the scene

- Implement one or more `Scene` subclasses with `construct()`, creating mobjects such as `Text`, `MathTex`, `Circle`, or `Axes` and animating them using `self.play(...)` and `self.wait(...)`.
- Use `Text` for plain text and `MathTex` or `Tex` for mathematical notation; TeX rendering requires a working LaTeX installation. Use timing, transitions, and narration or audio as requested.
- By default, add each new equation or item on a new line of the same screen, keeping earlier lines visible. Prefer this layout unless the user asks to start a new screen, clear the screen, or otherwise indicates they want a different layout.
- Use the full frame without adding visible borders. Keep the content within a central working area approximately 80% of the frame's width and height, leaving about 10% of each dimension as a margin at the corresponding edges. Make fonts, visuals, and spacing as large as practical within that area without clipping or overlapping. Check layouts throughout animations, not just at the start and end.
- For a single delivered video, prefer one scene; if multiple scenes are needed, assemble them into one final video in the specified order.
- Consult the upstream repository at https://github.com/ManimCommunity/manim/tree/main, especially its examples at https://github.com/ManimCommunity/manim/tree/main/example_scenes and documentation at https://docs.manim.community/en/stable/. Check the installed version and CLI help when APIs or options are uncertain:

  ```sh
  .venv/bin/python -m manim --version
  .venv/bin/python -m manim render --help
  ```

Example scene:

```python
from manim import Circle, Create, Scene, Text, UP, Write, config


class Example(Scene):
    def construct(self):
        title = Text("Example").to_edge(UP, buff=0.1 * config.frame_height)
        circle = Circle()
        self.play(Write(title), Create(circle))
        self.wait()
```

## Render and verify

Store all Manim-generated caches and intermediates, including text and TeX SVGs and partial movies, under `VideoFiles/.manim/`, not the repository-root `media/` directory. Pass `--media_dir VideoFiles/.manim` to every Manim render. For standalone Python experiments or tests that instantiate Manim objects outside the CLI, set the media directory before creating any objects:

```python
from manim import config

config.media_dir = "VideoFiles/.manim"
```

Keep any explicitly configured cache, text, TeX, or log paths under `VideoFiles/.manim/` as well. These paths are relative to the repository root.

For a script `VideoScripts/<stem>.py` containing a scene named `Example`, render a low-quality preview first, then the final video. Replace `<stem>` and `Example` with the actual names; select exactly one scene when using `-o`.

```sh
.venv/bin/python -m manim render -ql --format mp4 --media_dir VideoFiles/.manim -o <stem> VideoScripts/<stem>.py Example
.venv/bin/python -m manim render -qh --format mp4 --media_dir VideoFiles/.manim -o <stem> VideoScripts/<stem>.py Example
cp VideoFiles/.manim/videos/<stem>/1080p60/<stem>.mp4 VideoFiles/<stem>.mp4
```

The final command assumes the default high-quality settings (`1080p60`); if configuration or render options change the output directory, use the actual path reported by Manim instead. Keep intermediate files separate from the delivered video. Do not use `-s` for the final render: it produces only a still image. Use the requested resolution and format instead when specified, retaining the shared filename stem. Check the finished video exists, plays, and matches the prompt, including visual layout, timing, and any requested audio; correct issues before delivering it.

## Dependencies

Use existing packages where possible. If another Python package is necessary, install it only with `.venv/bin/python -m pip install ...` and add its installed version to `requirements.txt`, following the existing pinned format. Never install Python packages globally or in another environment. If an external tool or system dependency is missing, explain the blocker and ask the user how to provide it rather than installing it globally.
