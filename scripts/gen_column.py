"""Builds the whole page as ONE continuous green column made of stacked, seamless pictures.

Every picture is drawn in the same 1056-unit-wide space, 28 units in from each edge, over a slice of one page-long green background, so
neighbouring pictures join with no seam. Cards that already existed (hero, tiles, expertise, tech stack, contact) keep their own colours
and contents untouched; they simply sit inside the column. The paragraphs and headings are drawn as pictures too (their wording lives in
readme_content.py), so the green panel can reach all the way from the hero to the contact card."""
import base64
import re
import struct
import zlib
from html import escape

from assetlib import FONT, MUTED, OUT, WRITTEN, round_path
from gen_backing import CSS as BK_CSS, column_backing
from gen_compose import _inner, _namespace
from gen_hero import HERO_H
import readme_content as C

import os
TAB_BASE = os.environ.get("TAB_BASE", "https://github.com/anandapurva55")   # set to a branch address to test the tabs before merging
CW, M, R = 1056, 28, 22                      # column width, side margin, card corner radius
HEAD_A, HEAD_B, BODY, INK, LINK = "#82b4ff", "#aaa6ff", "#d9d5cc", "#f4f0e8", "#8dbcff"     # light text for the green sections


def set_theme(green):
    """Green sections use light text; the section with no panel behind it uses mid-tone text that reads on both GitHub themes."""
    global HEAD_A, HEAD_B, BODY, INK, LINK
    if green:
        HEAD_A, HEAD_B, BODY, INK, LINK = "#82b4ff", "#aaa6ff", "#d9d5cc", "#f4f0e8", "#8dbcff"
    else:
        HEAD_A, HEAD_B, BODY, INK, LINK = "#3b82e6", "#7c6ae6", "#737f8f", "#667385", "#4a8fe0"


# ------------------------------------------------------------------ text layout
def _runs(md):
    """'plain **bold** *italic*' -> [(text, 'n'|'b'|'i')]"""
    out = []
    for part in re.split(r"(\*\*.+?\*\*|\*.+?\*)", md):
        if not part:
            continue
        if part.startswith("**"):
            out.append((part[2:-2], "b"))
        elif part.startswith("*"):
            out.append((part[1:-1], "i"))
        else:
            out.append((part, "n"))
    return out


def _w(word, st, size):
    return len(word) * size * (.535 if st == "b" else .49)


def _units(md):
    """Words, where punctuation that touches a bold word (e.g. '**company**,') stays glued to it: [[(text, style), ...], ...]"""
    units, cur, glue = [], [], False
    for text, st in _runs(md):
        for tok in re.findall(r"\S+|\s+", text):
            if tok.isspace():
                if cur:
                    units.append(cur)
                    cur = []
                continue
            cur.append((tok, st))
    if cur:
        units.append(cur)
    return units


def layout(md, width, size):
    lines, cur, cw = [], [], 0
    sp = size * .27
    for u in _units(md):
        uw = sum(_w(t, st, size) for t, st in u)
        if cur and cw + sp + uw > width:
            lines.append(cur)
            cur, cw = [], 0
        cw += (sp if cur else 0) + uw
        cur.append(u)
    lines.append(cur)
    return lines


def text_lines(lines, x, y, size, lh):
    out = ""
    for i, ln in enumerate(lines):
        spans = ""
        for u in ln:
            for t, st in u:
                fill, wt, it = {"n": (BODY, 400, "normal"), "b": (INK, 700, "normal"), "i": (BODY, 400, "italic")}[st]
                spans += f'<tspan fill="{fill}" font-weight="{wt}" font-style="{it}">{escape(t)}</tspan>'
            spans += " "
        out += f'<text x="{x}" y="{y + i * lh}" xml:space="preserve" style="font-family:{FONT};font-size:{size}px">{spans.rstrip()}</text>'
    return out


def plain(md):
    return "".join(t for t, _ in _runs(md))


# ------------------------------------------------------------------ pieces
class Piece:
    def __init__(self, name, h, fg, href=None, anchor=None, alt="", corners=(0, 0, 0, 0), defs=""):
        self.name, self.h, self.fg, self.href, self.anchor, self.alt, self.corners, self.defs = name, h, fg, href, anchor, alt, corners, defs
        self.y0 = 0
        self.sec = None


def heading_piece(key, anchor):
    label = C.HEADINGS[key]
    h = 90
    fg = (f'<defs><linearGradient id="hg" gradientUnits="userSpaceOnUse" x1="{M}" y1="0" x2="{M + 560}" y2="0"><stop offset="0" stop-color="{HEAD_A}"/>'
          f'<stop offset="1" stop-color="{HEAD_B}"/></linearGradient><linearGradient id="hu" gradientUnits="userSpaceOnUse" x1="{M}" y1="0" x2="{CW - M}" y2="0">'
          f'<stop offset="0" stop-color="{HEAD_A}"/><stop offset="1" stop-color="{HEAD_B}"/></linearGradient></defs>'
          f'<text x="{M}" y="58" style="font:800 30px {FONT};fill:url(#hg);letter-spacing:-.3px">{escape(label)}</text>'
          f'<rect class="grow" x="{M}" y="71" width="{CW - 2 * M}" height="3" rx="1.5" fill="url(#hu)"/>')
    return Piece(f"c-{key}-h", h, fg, anchor=anchor, alt=label)


def quote_piece(name, md, bar=True):
    size, lh, x = 19, 29, M + (24 if bar else 0)
    lines = layout(md, CW - M - x - 16, size)
    h = 8 + len(lines) * lh + 14
    fg = text_lines(lines, x, 8 + 21, size, lh)
    if bar:
        fg = f'<rect x="{M}" y="8" width="4" height="{len(lines) * lh - 2}" rx="2" fill="#9ad8bd" fill-opacity=".55"/>' + fg
    return Piece(name, h, fg, alt=plain(md))


def link_piece(name, icon, label, text, url, note=None):
    h = 50
    ico = {"trophy": ('<defs><linearGradient id="gm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="1" stop-color="#e8a33a"/></linearGradient></defs>'
                      '<path d="M-8 -14L-2 -3L2 -5L-3 -14Z" fill="#5b8def"/><path d="M8 -14L2 -3L-2 -5L3 -14Z" fill="#35c6e8"/>'
                      '<circle cx="0" cy="4" r="9.5" fill="url(#gm)" stroke="#c98a22" stroke-width="1.2"/><circle cx="0" cy="4" r="6.2" fill="none" stroke="#fff3c4" stroke-width="1.2" stroke-opacity=".9"/>'
                      '<path d="M0 -0.6L1.4 2.6L4.8 3L2.3 5.3L3 8.6L0 6.9L-3 8.6L-2.3 5.3L-4.8 3L-1.4 2.6Z" fill="#fff8dc"/>'),
           "camera": ('<defs><linearGradient id="gp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8ab4ff"/><stop offset="1" stop-color="#a98bff"/></linearGradient></defs>'
                      '<rect x="-14" y="-11" width="28" height="19" rx="4" fill="url(#gp)"/><rect x="-11.5" y="-8.5" width="23" height="14" rx="2" fill="#10162b" fill-opacity=".55"/>'
                      '<path d="M-3 -5L5 -1.5L-3 2Z" fill="#fff"/><path d="M-5 12H5 M0 8V12" stroke="#a98bff" stroke-width="2.2" stroke-linecap="round"/>')}[icon]
    lw = len(label) * 19 * .56
    tx = M + 40
    fg = (f'<g transform="translate({M + 14},26)">{ico}</g>'
          f'<text x="{tx}" y="32" xml:space="preserve" style="font-family:{FONT};font-size:19px"><tspan fill="{INK}" font-weight="700">{escape(label)}</tspan> '
          f'<tspan fill="{LINK}" text-decoration="underline">{escape(text)}</tspan>'
          + (f' <tspan fill="{BODY}" font-style="italic">{escape(note)}</tspan>' if note else "") + '</text>')
    return Piece(name, h, fg, href=url, alt=f"{label} {text}" + (f" {note}" if note else ""))


def jpeg_size(path):
    d = path.read_bytes()
    i = 2
    while i < len(d):
        if d[i] != 0xFF:
            i += 1
            continue
        mk = d[i + 1]
        if 0xC0 <= mk <= 0xCF and mk not in (0xC4, 0xC8, 0xCC):
            h, w = struct.unpack(">HH", d[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack(">H", d[i + 2:i + 4])[0]
    raise ValueError("no size")


def slide_piece(name):
    jpg = OUT / "aws-nova-competition-results.jpg"
    w, h0 = jpeg_size(jpg)
    iw = CW - 2 * M
    ih = round(iw * h0 / w)
    data = base64.b64encode(jpg.read_bytes()).decode()
    fg = (f'<defs><clipPath id="sl"><rect x="{M}" y="0" width="{iw}" height="{ih}" rx="14"/></clipPath></defs>'
          f'<image href="data:image/jpeg;base64,{data}" x="{M}" y="0" width="{iw}" height="{ih}" clip-path="url(#sl)" preserveAspectRatio="xMidYMid slice"/>'
          f'<rect x="{M + .5}" y=".5" width="{iw - 1}" height="{ih - 1}" rx="13.5" fill="none" stroke="#fff" stroke-opacity=".14"/>')
    return Piece(name, ih + 14, fg, href=C.AWS_LINK["url"], alt=C.ALTS["aws-nova-competition-results"])


def raw(name):
    s = (OUT / name).read_text()
    (OUT / name).unlink(missing_ok=True)
    WRITTEN.discard(name)
    return s


def card_piece(name, raw_svg, x, y, scale=1.0, bottom=14, href=None, alt="", clip_corners=(R, R, R, R), top=0):
    w, h, inner = _inner(_namespace(raw_svg, f"{name}_"))
    cw, ch = w * scale, h * scale
    rid = f"cc{zlib.crc32(name.encode()) % 10**6}"
    fg = (f'<defs><clipPath id="{rid}"><path d="{round_path(cw, ch, *clip_corners)}"/></clipPath></defs>'
          f'<g transform="translate({x},{y + top})"><g clip-path="url(#{rid})"><svg width="{cw:g}" height="{ch:g}" viewBox="0 0 {w:g} {h:g}">{inner}</svg></g></g>')
    return Piece(name, top + ch + bottom, fg, href=href, alt=alt)


# ------------------------------------------------------------------ the page
GREEN = {"expertise": "green", "tech": "indigo"}        # the only sections with a panel behind them, and its colour


def build_pieces():
    set_theme(False)
    P, masters = [], {}

    def add(piece, row=None):
        piece.row = row or piece.name
        P.append(piece)
        return piece

    # ---- menu + hero: one card (tabs docked on the hero), drawn once and cut into six clickable slices
    grp = ""
    for k, (f, x, y) in enumerate([(f"nav-{n}.svg", i * 200, 0) for i, n in enumerate(("award", "projects", "expertise", "tech", "contact"))] + [("hero.svg", 0, 84)]):
        w, h, inner = _inner(_namespace(raw(f), f"t{k}_"))
        grp += f'<svg x="{x}" y="{y}" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}">{inner}</svg>'
    masters["top"] = dict(h=M + 84 + HERO_H, first="c-tab-awards", corners=(R, R, 0, 0),
                          content=(f'<defs><clipPath id="mt"><path d="{round_path(1000, 84 + HERO_H, R, R, R, R)}"/></clipPath></defs><g transform="translate({M},{M})">'
                                   f'<g clip-path="url(#mt)"><rect width="1000" height="{84 + HERO_H}" fill="#0e0f11"/>{grp}</g></g>'))
    xs = [0, M + 200, M + 400, M + 600, M + 800, CW]
    for i, key in enumerate(("awards", "projects", "expertise", "tech", "contact")):
        tgt = {"awards": "c-ford-text", "projects": "c-projects-text", "expertise": "expertise-card", "tech": "tech-card", "contact": "contact-card"}[key]   # inside each section, so the tab opens it and scrolls there
        p = add(Piece(f"c-tab-{key}", M + 84, None, href=f"{TAB_BASE}#user-content-{tgt}", alt=C.ALTS[f"top-{key}"]), "tabs")
        p.master, p.window, p.w = "top", (xs[i], 0, xs[i + 1] - xs[i], M + 84), xs[i + 1] - xs[i]
    p = add(Piece("c-hero", HERO_H, None, anchor="hero-card", alt=C.ALTS["top-hero"]))
    p.master, p.window, p.w = "top", (0, M + 84, CW, HERO_H), CW

    # ---- awards
    add(heading_piece("award", "award"))                 # the section's broad title; each award below is a heading inside it
    sub = add(heading_piece("ford", "ford"))
    sub.name = "c-ford-sub"                              # a heading inside the Awards section, not a section of its own
    add(quote_piece("c-ford-text", C.FORD))
    sub = add(heading_piece("trianz", "trianz"))
    sub.name = "c-trianz-sub"
    add(quote_piece("c-award-text", C.AWARD))
    add(slide_piece("c-award-slide"))
    add(link_piece("c-award-link1", "trophy", C.AWS_LINK["label"], C.AWS_LINK["text"], C.AWS_LINK["url"]))
    add(link_piece("c-award-link2", "camera", C.DEMO_LINK["label"], C.DEMO_LINK["text"], C.DEMO_LINK["url"], C.DEMO_LINK["note"]))
    sub = add(heading_piece("commendation", "commendation"))
    sub.name = "c-commendation-sub"                      # a heading inside the Awards section, not a section of its own
    add(quote_piece("c-commendation-text", C.COMMENDATION))
    sub = add(heading_piece("academic", "academic"))
    sub.name = "c-academic-sub"                          # a heading inside the Awards section, not a section of its own
    add(quote_piece("c-academic-text", C.ACADEMIC))

    # ---- projects
    add(heading_piece("projects", "projects"))
    add(quote_piece("c-projects-text", C.PROJECTS_INTRO, bar=False))
    urls = {"claims": "agentic-claims-adjudication-aws", "mcp-bench": "multi-source-mcp-benchmark", "multicloud": "multi-cloud-mcp-server",
            "causal": "antimicrobial-stewardship-causal-inference-llm-agent-benchmark", "complaint": "hybrid-complaint-risk-ai", "taxi": "nyc-taxi-forecasting"}
    link = lambda k: f"https://github.com/anandapurva55/{urls[k]}"
    add(card_piece("c-tile-claims", raw("tile-claims.svg"), M, 0, 1.0, href=link("claims"), alt=C.ALTS["tile-claims"]))
    half = 486 / 500
    for n, (left, right) in enumerate((("mcp-bench", "multicloud"), ("causal", "complaint"))):
        a = add(card_piece(f"c-tile-{left}", raw(f"tile-{left}.svg"), M, 0, half, href=link(left), alt=C.ALTS[f"tile-{left}"]), f"pair{n}")
        b = add(card_piece(f"c-tile-{right}", raw(f"tile-{right}.svg"), 14, 0, half, href=link(right), alt=C.ALTS[f"tile-{right}"]), f"pair{n}")
        a.half, b.half, a.w, b.w = 0, 1, CW / 2, CW / 2
    add(card_piece("c-tile-taxi", raw("tile-taxi.svg"), M, 0, 1.0, href=link("taxi"), alt=C.ALTS["tile-taxi"]))

    # ---- expertise and tech stack: the existing cards, unchanged, on the green panel
    set_theme(False)                                     # headings never sit on green
    add(heading_piece("expertise", "expertise"))
    set_theme(True)
    add(card_piece("c-expertise", raw("stack.svg"), 0, 0, 1.0, alt=C.ALTS["stack"], clip_corners=(0, 0, 0, 0))).anchor = "expertise-card"
    set_theme(False)
    add(heading_piece("tech", "tech"))
    set_theme(True)
    add(card_piece("c-tech", raw("toolbox.svg"), 0, 0, 1.0, alt=C.ALTS["toolbox"], clip_corners=(0, 0, 0, 0))).anchor = "tech-card"

    # ---- contact: the card and its two buttons, one card cut into three clickable slices
    set_theme(False)
    add(heading_piece("contact", "contact"))
    grp = ""
    for k, (f, x, y) in enumerate((("cta.svg", 0, 0), ("bar-email.svg", 0, 352), ("bar-whatsapp.svg", 500, 352))):
        w, h, inner = _inner(_namespace(raw(f), f"k{k}_"))
        grp += f'<svg x="{x}" y="{y}" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}">{inner}</svg>'
    ch = 352 + 134
    masters["contact"] = dict(h=ch + M, first="c-contact-card", corners=(0, 0, R, R),
                              content=(f'<defs><clipPath id="mc"><path d="{round_path(1000, ch, R, R, R, R)}"/></clipPath></defs><g transform="translate({M},0)">'
                                       f'<g clip-path="url(#mc)"><rect width="1000" height="{ch}" fill="#17191d"/>{grp}</g></g>'))
    for key, win, href, anchor in (("card", (0, 0, CW, 352), None, "contact-card"), ("email", (0, 352, CW / 2, ch - 352 + M), "mailto:anandapurva228@gmail.com", None),
                                   ("whatsapp", (CW / 2, 352, CW / 2, ch - 352 + M), "https://wa.me/917903283465", None)):
        p = add(Piece(f"c-contact-{key}", win[3], None, href=href, anchor=anchor, alt=C.ALTS[f"contact-{key}"]), "bars" if key != "card" else None)
        p.master, p.window, p.w = "contact", win, win[2]
    sec = None                                           # tabs + hero stay outside; every later heading opens a collapsible section
    for p in P:
        if p.name.startswith("c-") and p.name.endswith("-h"):
            sec = p.name[2:-2]
        p.sec = sec
    return P, masters


def write_all(P, masters):
    # vertical offsets, restarting in every collapsible section so a collapsed heading still has its own complete green background;
    # pieces that share a row (tabs, half tiles, buttons) share one offset
    y, rows, prev, totals = 0, {}, object(), {}
    for p in P:
        if p.sec != prev:
            y, prev = 0, p.sec
        if p.row not in rows:
            rows[p.row] = [y, p.h]
            y += p.h
        else:
            rows[p.row][1] = max(rows[p.row][1], p.h)
        totals[p.sec] = y
    for p in P:
        p.y0, p.h = rows[p.row]
    for p in P:
        total = totals[p.sec]
        if getattr(p, "master", None):
            m = masters[p.master]
            ym = next(q for q in P if q.name == m["first"]).y0
            wx, wy, ww, wh = p.window
            if p.sec not in GREEN:
                body = m["content"]
            else:
                bdefs, bbody = column_backing(CW, total, ym, m["h"], GREEN[p.sec])
                body = (f'<defs>{bdefs}<clipPath id="oc"><path d="{round_path(CW, m["h"], *m["corners"])}"/></clipPath></defs>'
                        f'<g clip-path="url(#oc)">{bbody}{m["content"]}</g>')
            if p.sec in GREEN:
                body = f'<style>{BK_CSS}</style>' + body
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{ww:g}" height="{wh:g}" viewBox="{wx:g} {wy:g} {ww:g} {wh:g}">{body}</svg>')
        else:
            w = getattr(p, "w", CW)
            keyframes = "@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}.grow{transform-box:fill-box;transform-origin:0 50%;animation:grow 1.2s ease-out both}"
            if p.sec not in GREEN or p.name.endswith("-h"):                                       # transparent: the page shows through
                svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{p.h:g}" viewBox="0 0 {w:g} {p.h:g}"><style>{keyframes}</style>{p.fg}</svg>'
            else:
                bdefs, bbody = column_backing(CW, total, p.y0, p.h, GREEN[p.sec])
                shift = f' transform="translate({-w * getattr(p, "half", 0)},0)"' if hasattr(p, "half") else ""
                svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{p.h:g}" viewBox="0 0 {w:g} {p.h:g}"><defs>{bdefs}</defs>'
                       f'<style>{BK_CSS}{keyframes}</style><g{shift}>{bbody}</g>{p.fg}</svg>')
        (OUT / f"{p.name}.svg").write_text(svg, encoding="utf-8")
        WRITTEN.add(f"{p.name}.svg")
    return totals


def readme_block(P):
    """The README body. The hero stays as it is; every section after it is a collapsed <details> whose summary is its heading picture."""
    out, lines, prev_row, cur = [], [], None, False

    def flush():
        if lines:
            out.append("\n".join(lines))
            lines.clear()

    for p in P:
        if p.sec != cur:
            flush()
            if isinstance(cur, str):
                out.append("</details>")
            cur, prev_row = p.sec, None
            if cur is not None:
                out.append("<details>")
        pct = f"{(getattr(p, 'w', CW) / CW) * 100:.4f}".rstrip("0").rstrip(".")
        if hasattr(p, "half"):
            pct = "49.99"                              # both halves equal, so they have exactly the same height and no hairline between rows
        if p.name.endswith("-h"):
            pct = "92"                                 # leaves room for the open/close arrow on the same line (GitHub's column is narrower than my local test)
        img = f'<img src="assets/{p.name}.svg" alt="{escape(p.alt, quote=True)}" width="{pct}%" align="{"middle" if p.name.endswith("-h") else "top"}"/>'
        tag = f'<a href="{escape(p.href)}">{img}</a>' if p.href else f'<a name="{p.anchor or p.name}">{img}</a>'
        if p.name.endswith("-h"):
            out.append(f"<summary>{tag}</summary>")
        elif lines and p.row == prev_row and p.row is not None:
            lines[-1] += tag
        else:
            lines.append(tag)
        prev_row = p.row
    flush()
    if isinstance(cur, str):
        out.append("</details>")
    return '<div align="center">\n' + "\n".join(out) + "\n</div>\n"
