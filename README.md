# WeingartenVideo

The repository used for my video on my [YouTube channel](https://www.youtube.com/@joe-epsilon-delta).

This work is from many years ago ([here](https://quantum-journal.org/papers/q-2023-05-23-1017/) is my paper).
The paper is about physics, but this video is just about one particular calculation that was interesting.
I always had a passive interest in animating something about it, and now that the barrier to make [manim](https://www.manim.community/) videos is so low with LLMs, I finally got around to doing it.

I structured this repo to use skills (see [.github/skills](.github/skills/)).
The skills in this repository for manim were created by copilot with me simply describing what I wanted.
I mentioned some asthetic and color choices, and asked it to always edit skills to maintain a consistency of colors across video files.

Everything outside of the [.github](.github/) and [VideoScripts](VideoScripts/) folders are written by me.
I then asked copilot (using the skills) to create videos using manim from my prompts in [VideoPrompts](VideoPrompts/), and had a little back and forth with it.
So I had a video file for each prompt file.
I then used Clipchamp to stitch them together and line them up with text-to-speech audio available in Clipchamp.
(I had originally recorded myself, but decided to go with the AI voice instead).

Specifically,
I wrote a prompt for each clip (`VideoPrompts/<identifier>.md`).
I then asked copilot to create a manim video from the prompt (`VideoFiles/<identifier>.mp4`, gitignored).
I wrote what I planned to say for each such clip (`Transcript/<identifier>.md`).
I then put everything together in Clipchamp, used Clipchamp to create spoken audio from the transcripts, and made some minor edits.
Here is the identifer order:

1. title-screen
2. ai-disclosure (not manim, so no prompt; I just recorded my screen)
3. crazy-formula
4. page-curves-paper.png (not manim, so no prompt; I just recorded my screen)
5. defining-the-problem
6. matrix-multiplication
7. problem-in-indices
8. weingarten (not manim, so no prompt; I just recorded my screen)
9. asymptotic-problem
10. polynomial
11. symmetry
12. symmetry-proof
13. expand-polynomial-equations
14. integer-sequence
15. oeis (not manim, so no prompt; I just recorded my screen)
16. candidate-solution
17. appendix
