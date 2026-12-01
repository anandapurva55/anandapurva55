#!/usr/bin/env python3
"""Generates every visual used by README.md as animated-but-calm SVG.

GitHub never runs JavaScript in READMEs, but it renders SVG (with CSS animation) inside <img>.
Everything here is pure SVG + CSS, honours prefers-reduced-motion, and inlines brand logos from
assets/logos (fetched by scripts/fetch_logos.py) because an SVG shown through <img> cannot load
external images.   Run:  python3 scripts/generate_assets.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import gen_column
import gen_compose
import gen_frame
import gen_hero
import gen_nav
import gen_sections
import gen_repos
import gen_stack
import gen_toolbox
from assetlib import AM, EM, LAV, OUT, ROSE, SKY

if __name__ == "__main__":
    for stale in ("stats.svg", "award.svg", "h-connect.svg", "education.svg", "experience.svg", "h-edu.svg", "h-exp.svg", "pipeline.svg",
                  "h-projects.svg", "h-work.svg", "h-rel.svg", "capabilities.svg", "reliability.svg", "tech.svg", "btn-linkedin.svg",
                  "tile-causal.svg.bak"):
        (OUT / stale).unlink(missing_ok=True)
    gen_hero.hero()
    gen_repos.generate()
    gen_stack.stack(column=True)
    n_logo, n_mono = gen_toolbox.toolbox(column=True)
    gen_nav.generate(sum(len(g[3]) for g in gen_toolbox.GROUPS))
    gen_hero.cta()
    # the whole page is one continuous green column of seamless pictures (see gen_column.py)
    pieces, masters = gen_column.build_pieces()
    gen_column.write_all(pieces, masters)
    (Path(__file__).resolve().parent.parent / "README.md").write_text(gen_column.readme_block(pieces), encoding="utf-8")
    # Content-hashed filenames. GitHub redirects image requests and drops any ?query, so a version tag is useless;
    # the only reliable cache-buster is a filename that changes whenever the image changes.
    import hashlib, re
    from assetlib import WRITTEN
    readme = Path(__file__).resolve().parent.parent / "README.md"
    txt = readme.read_text()
    for name in sorted(WRITTEN):
        f = OUT / name
        if not f.exists():
            continue
        stem, ext = f.stem, f.suffix
        new = f"{stem}.{hashlib.sha256(f.read_bytes()).hexdigest()[:8]}{ext}"
        for old in OUT.glob(f"{stem}.????????{ext}"):          # drop older hashed copies of the same image
            if old.name != new:
                old.unlink()
        txt = re.sub(rf"assets/{re.escape(stem)}(?:\.[0-9a-f]{{8}})?{re.escape(ext)}(?:\?v=[0-9a-f]+)?", f"assets/{new}", txt)
        f.replace(OUT / new)                                   # the hashed file is the published one
    readme.write_text(txt)
    stems = {Path(n).stem for n in WRITTEN}
    for f in OUT.glob("*.svg"):                      # drop pictures nothing uses any more (older layouts)
        if re.sub(r"\.[0-9a-f]{8}$", "", f.stem) not in stems:
            f.unlink()
    print(f"assets written: {len([p for p in OUT.iterdir() if p.is_file()])}  (toolbox: {n_logo} logos, {n_mono} monograms)")
