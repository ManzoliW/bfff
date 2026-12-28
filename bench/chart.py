"""Draws the chart at the top of the README from the raw results, for light and dark pages.

usage: chart.py RESULTS_DIR OUT_DIR

Reads server-find.json, rivals.json and linux-mimalloc.json, writes speed-light.svg and speed-dark.svg.
"""
import json, os, statistics, sys
from xml.sax.saxutils import escape

WIDTH, NAMES, BAR, ROW, GROUP = 760, 190, 18, 26, 34
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
# text, quieter text, bfff, the others: on GitHub's page colours
THEMES = {"light": ("#1f2328", "#59636e", "#dc1e3a", "#8c959f"), "dark": ("#f0f6fc", "#9198a1", "#e5344e", "#6e7681")}


def groups(results):
    with open(os.path.join(results, "server-find.json")) as f:
        find = json.load(f)
    with open(os.path.join(results, "rivals.json")) as f:
        rivals = json.load(f)
    with open(os.path.join(results, "linux-mimalloc.json")) as f:
        fuzzy = next(r for r in json.load(f)["corpora"]["linux"]["fuzzy"] if r["threads"] == 4)
    commands = [v for k, v in find.items() if k.startswith("0.4.0: command linux 4thr ")]
    assert len(commands) == 5, len(commands)
    mean = lambda name: statistics.mean(statistics.median(c[name]) for c in commands)
    absent = rivals["grep linux 4thr FFF_BENCH_absent (0 lines)"]
    grep = lambda name: statistics.median(absent[name])
    return [
        ("Find a file by name, average of five searches", [("ripgrep | fzf", mean("rg --files | fzf")), ("bfff find", mean("bfff find"))]),
        ("Search every file for a word that is nowhere", [("ripgrep", grep("rg")), ("bfff grep", grep("bfff")), ("bfff grep --indexed", grep("bfff --indexed"))]),
        ("The search alone, seven queries, with the file list already in memory", [("fff (Rust)", fuzzy["fff"]), ("bfff (Blood)", fuzzy["bfff"])]),
    ]


def shown(ms):
    return f"{ms:.0f} ms" if ms >= 10 else f"{ms:.1f} ms"


def draw(data, title, theme):
    text, quiet, accent, other = THEMES[theme]
    out, y = [], 16
    out.append(f'<text x="0" y="{y}" font-size="13" fill="{quiet}">{escape(title)}</text>')
    for heading, rows in data:
        y += GROUP
        out.append(f'<text x="0" y="{y}" font-size="14" font-weight="600" fill="{text}">{escape(heading)}</text>')
        y += 12
        slowest = max(ms for _, ms in rows)
        for name, ms in rows:
            w = max(6, ms / slowest * (WIDTH - NAMES - 80))
            middle = y + BAR / 2 + 4.5
            out.append(f'<text x="0" y="{middle}" font-size="13" fill="{text}">{escape(name)}</text>')
            out.append(f'<path d="M{NAMES} {y}h{w - 4:.1f}a4 4 0 0 1 4 4v{BAR - 8}a4 4 0 0 1 -4 4h-{w - 4:.1f}z" fill="{accent if name.startswith("bfff") else other}"/>')
            out.append(f'<text x="{NAMES + w + 8:.1f}" y="{middle}" font-size="13" fill="{text}">{shown(ms)}</text>')
            y += ROW
        y -= ROW - BAR
    words = f"{title}. " + " ".join(f"{h}: " + ", ".join(f"{n} {shown(ms)}" for n, ms in rows) + "." for h, rows in data)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {y + 6}" width="{WIDTH}" height="{y + 6}" role="img" aria-labelledby="t" font-family="{FONT}">\n'
            f'<title id="t">{escape(words)}</title>\n' + "\n".join(out) + "\n</svg>\n"), words


def main():
    results, out = sys.argv[1:3]
    data = groups(results)
    for theme in THEMES:
        svg, words = draw(data, "Linux kernel sources, 4 threads. Milliseconds, shorter is better", theme)
        with open(os.path.join(out, f"speed-{theme}.svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
    print(words)


main()
