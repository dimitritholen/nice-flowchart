import pathlib
import re
from xml.sax.saxutils import escape

_TEMPLATE = pathlib.Path(__file__).with_name("template.svg").read_text()
_HEAD = _TEMPLATE[: _TEMPLATE.index("</defs>") + len("</defs>")]


def text_width(s, bold=True):
    return len(s) * (7 if bold else 6)


def _t(x, y, s, cls="label"):
    return f'<text class="{cls}" x="{x:g}" y="{y:g}" dy="0.35em" text-anchor="middle">{escape(s)}</text>'


def _pill(cls, tcls, x, y, w, h, s):
    w = w or text_width(s) + 28
    return f'<rect class="{cls}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{h / 2:g}"/>' + _t(x + w / 2, y + h / 2, s, tcls)


def option(x, y, s, w=None, num=None):
    if num is None:
        return _pill("option", "label", x, y, w, 28, s)
    w = w or text_width(s) + 56
    return (
        f'<rect class="option" x="{x:g}" y="{y:g}" width="{w:g}" height="28" rx="14"/>'
        f'<circle class="num" cx="{x + 16:g}" cy="{y + 14:g}" r="9"/>'
        + _t(x + 16, y + 14, str(num), "num-text")
        + _t(x + 16 + (w - 16) / 2, y + 14, s)
    )


def action(x, y, s, w=None):
    return _pill("action", "action-text", x, y, w, 32, s)


def end_ok(x, y, s, w=None):
    return _pill("end-ok", "end-ok-text", x, y, w, 28, s)


def end_err(x, y, s, w=None):
    return _pill("end-err", "end-err-text", x, y, w or text_width(s, False) + 24, 24, s)


def system(cx, cy, lines, r=30):
    o = f'<circle class="system" cx="{cx:g}" cy="{cy:g}" r="{r:g}"/>'
    return o + "".join(_t(cx, cy + (i - (len(lines) - 1) / 2) * 15, l) for i, l in enumerate(lines))


def decision(cx, cy, r, lines):
    o = f'<polygon class="decision" points="{cx:g},{cy - r:g} {cx + r:g},{cy:g} {cx:g},{cy + r:g} {cx - r:g},{cy:g}"/>'
    return o + "".join(_t(cx, cy + (i - (len(lines) - 1) / 2) * 15, l) for i, l in enumerate(lines))


def screen(cx, y, captions, ui=None, caption="below"):
    o = f'<rect class="screen" x="{cx - 17:g}" y="{y:g}" width="34" height="60" rx="6"/>'
    if ui == "snackbar":
        o += f'<rect class="screen-ui" x="{cx - 17:g}" y="{y + 50:g}" width="34" height="10" rx="2"/>'
    elif ui == "popup":
        o += f'<rect class="screen-ui" x="{cx - 7:g}" y="{y + 23:g}" width="14" height="14" rx="2"/>'
    if caption == "right":
        return o + "".join(
            f'<text class="caption" x="{cx + 27:g}" y="{y + 30 + (i - (len(captions) - 1) / 2) * 14:g}" dy="0.35em">{escape(c)}</text>'
            for i, c in enumerate(captions)
        )
    return o + "".join(
        f'<text class="caption" x="{cx:g}" y="{y + 78 + i * 14:g}" text-anchor="middle">{escape(c)}</text>' for i, c in enumerate(captions)
    )


def edge(d, dashed=False):
    return f'<path class="edge{" dashed" if dashed else ""}" d="{d}" marker-start="url(#dot)" marker-end="url(#arrow)"/>'


def tag(cx, cy, s):
    w = text_width(s, False) + 20
    return f'<rect class="tag" x="{cx - w / 2:g}" y="{cy - 10:g}" width="{w:g}" height="20" rx="10"/>' + _t(cx, cy, s, "tag-text")


def ok(x, y):
    return f'<circle class="badge-ok" cx="{x:g}" cy="{y:g}" r="9"/><path class="badge-mark" d="M{x - 4:g},{y:g} L{x - 1:g},{y + 3:g} L{x + 4.5:g},{y - 3:g}"/>'


def err(x, y):
    return (
        f'<circle class="badge-err" cx="{x:g}" cy="{y:g}" r="9"/>'
        f'<path class="badge-mark" d="M{x - 3.5:g},{y - 3.5:g} L{x + 3.5:g},{y + 3.5:g} M{x + 3.5:g},{y - 3.5:g} L{x - 3.5:g},{y + 3.5:g}"/>'
    )


def write(stem, width, height, nodes, edges, labels, modes=("light",)):
    head = re.sub(r'viewBox="[^"]+" width="\d+" height="\d+"', f'viewBox="0 0 {width} {height}" width="{width}" height="{height}"', _HEAD)
    body = f'<rect class="bg" width="{width}" height="{height}"/>\n' + "\n".join([*nodes, *edges, *labels])
    paths = []
    for m in modes:
        path = pathlib.Path(f"{stem}.svg" if len(modes) == 1 else f"{stem}-{m}.svg")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(head.replace('class="fc light"', f'class="fc {m}"') + "\n" + body + "\n</svg>\n")
        paths.append(path)
    return paths
