"""The large backing panel behind the boxes of the Expertise and Tech Stack cards: a deep, layered green blend (not a flat fill) with
soft aurora glows drifting slowly and a faint dot field, in the same spirit as the hero card. The boxes drawn on it keep their own colours."""

CSS = ("@keyframes bk-drift{0%,100%{transform:translate(-60px,0)}50%{transform:translate(90px,40px)}}"
       ".bk-a{animation:bk-drift 14s ease-in-out infinite}.bk-b{animation:bk-drift 18s ease-in-out infinite reverse}")

GLOWS = ("#2fe3a2", "#35c6e8", "#8f86f0", "#b6e36a")          # emerald, sky teal, violet, lime


def backing(w, h):
    defs = ('<linearGradient id="bk-base" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#0f3a2b"/><stop offset=".34" stop-color="#0c2a2c"/><stop offset=".66" stop-color="#112a3c"/><stop offset="1" stop-color="#103726"/></linearGradient>'
            + "".join(f'<radialGradient id="bk-g{i}"><stop offset="0" stop-color="{c}" stop-opacity=".42"/><stop offset=".5" stop-color="{c}" stop-opacity=".16"/>'
                      f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for i, c in enumerate(GLOWS))
            + '<pattern id="bk-dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.2" fill="#c9ffe6" fill-opacity=".11"/></pattern>'
            + f'<clipPath id="bk-clip"><rect width="{w}" height="{h}"/></clipPath>')
    step, glows, k, y = 330, "", 0, 40
    while y < h + step / 2:                                    # glows alternate down both edges, so tall cards stay rich all the way
        x = w * (.04 if k % 2 == 0 else .96)
        glows += (f'<ellipse class="{"bk-a" if k % 2 == 0 else "bk-b"}" style="animation-delay:{-k * 2.7:.1f}s" cx="{x:.0f}" cy="{y}" rx="{w * .44:.0f}" ry="290" '
                  f'fill="url(#bk-g{k % len(GLOWS)})"/>')
        y += step
        k += 1
    body = (f'<g clip-path="url(#bk-clip)"><rect width="{w}" height="{h}" fill="url(#bk-base)"/>{glows}<rect width="{w}" height="{h}" fill="url(#bk-dots)"/></g>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="21.5" fill="none" stroke="#7fe8c0" stroke-opacity=".18"/>')
    return defs, body


# ------------------------------------------------------------------ the whole-page column
PALETTES = {"green": (["#0f3a2b", "#0c2a2c", "#112a3c", "#103726"], GLOWS),
            "indigo": (["#171b3d", "#14264d", "#1a2050", "#1b1f45"], ("#7aa2ff", "#35c6e8", "#b09ee5", "#8f86f0"))}


def column_backing(w, total, y0, h, pal="green"):
    """The green blend for ONE slice (y0 .. y0+h) of the page-long column. Every slice is drawn in the same coordinate system (0 .. total),
    so neighbouring slices join without a seam: same gradient, same glows, same dot field."""
    cyc, glow_cols = PALETTES[pal]
    n = max(2, round(total / 1700) * 2)
    top = min(.5, 90 / total)                                  # a collapsed heading is the section's top 90 units, so keep them one flat green
    stops = f'<stop offset="0" stop-color="{cyc[0]}"/><stop offset="{top:.4f}" stop-color="{cyc[0]}"/>' + "".join(
        f'<stop offset="{top + (1 - top) * i / n:.4f}" stop-color="{cyc[0] if i == n else cyc[i % 4]}"/>' for i in range(1, n + 1))   # both ends match, so sections join
    defs = (f'<linearGradient id="bk-base" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{total}">{stops}</linearGradient>'
            + "".join(f'<radialGradient id="bk-g{i}"><stop offset="0" stop-color="{c}" stop-opacity=".40"/><stop offset=".5" stop-color="{c}" stop-opacity=".15"/>'
                      f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for i, c in enumerate(glow_cols))
            + '<pattern id="bk-dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.2" fill="#c9ffe6" fill-opacity=".11"/></pattern>')
    step, glows, k, y = 330, "", 0, 40
    while y < total + step / 2:
        if y0 - 300 < y < y0 + h + 300 and 300 < y < total - 300:   # only glows that reach this slice, and none at a section's ends so neighbours join
            x = w * (.04 if k % 2 == 0 else .96)
            glows += (f'<ellipse class="{"bk-a" if k % 2 == 0 else "bk-b"}" style="animation-delay:{-k * 2.7:.1f}s" cx="{x:.0f}" cy="{y}" rx="{w * .44:.0f}" ry="290" '
                      f'fill="url(#bk-g{k % len(GLOWS)})"/>')
        y += step
        k += 1
    body = (f'<g transform="translate(0,{-y0})"><rect width="{w}" height="{total}" fill="url(#bk-base)"/>{glows}<rect width="{w}" height="{total}" fill="url(#bk-dots)"/></g>')
    return defs, body
