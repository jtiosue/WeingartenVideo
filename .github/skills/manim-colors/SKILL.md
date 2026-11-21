---
name: manim-colors
description: Apply and maintain the shared color scheme whenever creating or editing a Manim video. Also use whenever the user asks to change video colors, recolor symbols or parameters, or change the palette or color scheme, even without requesting a new video.
---

# Shared Manim color scheme

This file is the authoritative, self-contained color registry for all future
Manim videos in this repository. Read it before creating or editing a video.
Do not import a palette from another video script or require that script to
exist. Apply the registered colors consistently across scenes, equations,
captions, legends, and corresponding visual objects.

## Color registry

Use the exact hex values below, rather than approximate named colors.

| Symbol or role | Meaning | Hex color |
| --- | --- | --- |
| $k$ | Range size, including the upper bound of the $i$ sums | `#58C4DD` |
| $r$ | Ratio in $k = rn$ | `#FC6255` |
| $n$ | Ambient dimension, including the upper bound of the $j$ sums | `#83C167` |
| $\ell$ | Order parameter, including occurrences in $2\ell$ | `#FFFF00` |
| $\operatorname{Wg}$ | Weingarten function name, not its entire argument list | `#C99CFF` |
| $C$ | Catalan number symbol, not its entire subscript | `#FFAD66` |
| $\delta$ | Kronecker delta symbol, not its entire subscript | `#5CD0B3` |
| $\Pi$ | Projection matrix symbol in $\Pi_k$ | `#E377C2` |
| $W$ | Matrix defined by the product of projections and unitary matrices | `#9467BD` |
| $U$ | Unitary matrix, including occurrences in $\mathrm U(n)$ and $\mathrm dU$ | `#1F77B4` |
| $f$ | Limiting trace function in $f_\ell(r)$ | `#FF7F0E` |
| $A$ | Arbitrary matrix in the projection trace calculation | `#BCBD22` |
| $C$ (matrix-multiplication video) | Product matrix $C=\Pi_k A$, not the Catalan number | `#8CBEED` |
| $\alpha$ | Polynomial coefficients $\alpha_d^{(\ell)}$ in $f_\ell(r)$ | `#E6B4A8` |
| $V$ | Orthogonal change of basis relating complementary projections | `#D4A6FF` |
| $g$ | Test function in the Haar-invariance identity | `#A6CEE3` |
| $F$ | Gauss hypergeometric function symbol in ${}_2F_1$, not its indices or arguments | `#A8B8FF` |
| $\lambda$ | Singular values of a COE subblock, contributing $\lambda_i^{2\ell}$ to the trace | `#FF9DA7` |
| Neutral foreground | Ordinary prose, operators, punctuation, numbers, and unassigned existing notation | `#FFFFFF` |
| Background | Default scene background | `#000000` |

Color each mathematical token, including tokens inside arguments, subscripts,
superscripts, and prose containing mathematics. For example, in
$\operatorname{Wg}(\sigma,n)$ the function name is purple, $n$ is green, and the
remaining notation is white. In $\delta_{i_{2\ell}',i_1}$ only $\delta$ is teal
and $\ell$ is yellow; indices, numerals, and punctuation remain white.

Existing unassigned notation includes $i$, $j$, $q$, $\sigma$, $\tau$, $S$,
and lowercase $c$; keep it neutral unless the user requests otherwise.
Uppercase $C$ and lowercase $c$ are distinct. Match complete mathematical
tokens, not letters within prose or LaTeX command names. Preserve a parameter's
color through primes, indices, and powers; do not color its entire enclosing
expression. Aliases for the same mathematical quantity share its color.
Decorative text emphasis may use the palette without creating a parameter
assignment.

For Manim color arguments, use `#RRGGBB`. If using LaTeX
`\textcolor[HTML]{RRGGBB}{...}`, omit the hash and include `xcolor` in the TeX
preamble. Use token isolation or token-aware substitution so applying a color
does not accidentally color unrelated glyphs.

## New parameters: extend this registry

Before writing each video's script:

1. Read this registry and inspect all Python source files under `VideoScripts/`
   for the proposed parameters, their meanings, aliases, and existing colors.
   Do not treat generated caches as source files.
2. Reuse registered assignments. If an existing parameter is absent from the
   registry, preserve its established color (or neutral white if uncolored),
   and document that assignment here when needed. If scripts disagree, this
   registry takes precedence. Do not assign a fresh color merely because an
   existing parameter is absent from this table.
3. If a genuinely new mathematical parameter or quantity has not appeared in
   any other script and is not already registered here, choose a new color.
   Use an exact hex value that is distinct from assigned parameter colors,
   readable against the background, and distinguishable from nearby colors.
   Do not allocate colors for incidental dummy indices, numerical literals,
   or syntax. A renamed existing quantity is not a new parameter; a reused
   symbol with a different meaning needs a clearly scoped registry entry.
4. Before finishing the video, edit the registry table in **this skill file**
   to record each new parameter, its meaning or scope, aliases if any, and its
   exact hex color. Use that same value in the script. This persistence is
   required without waiting for a separate user request.
5. Check the rendered video for consistent token colors, including during
   transforms and transitions. Do not silently recolor older scripts or
   regenerate older videos when extending the registry.

## User-requested color changes

Trigger this skill on any request to change a video's colors or color scheme,
including edits to existing videos and one-off recoloring requests.

Ask the user whether the requested scheme should become the shared default for
future videos by updating this skill, or apply only to the requested video.
Use the agent's user-question tool when available. Do not silently assume that
a local recoloring request authorizes changing the shared registry. If the
user already explicitly specified whether to persist the scheme, follow that
answer without asking again.

- If confirmed as the future default, update the affected registry entries
  here, including foreground/background roles if requested, and apply the new
  values to the requested work. Unchanged assignments remain in force.
- If video-only or the user declines to decide, retain the shared assignments
  and record the local override in the video's prompt or script. Apply the
  requested override only to that video.

Do not change unrelated existing videos unless the user requests it. Continue
to register genuinely new parameters even when a video has local overrides,
keeping any video-only color distinct from its documented shared default.
