"""Two-master interpolation at the level of the drawing instructions.

Both master files issue the same drawing calls in the same order, with
different numbers. Running a master records those numbers; an in-between
weight replays the calls with interpolated numbers, so every stroke, bowl
and joint is constructed afresh rather than traced from finished outlines.
"""
import importlib
import sys

import geom
from geom import minus, union  # noqa: F401  (re-exported to the masters)


class State:
    rec, play, i, t = [], None, 0, None
    glyphs, accented = {}, {}


def _isnum(a):
    return isinstance(a, (int, float)) and not isinstance(a, bool)


def _nums(name, args):
    """Pass numbers through the tape: record them, or swap in a blend."""
    flat = []
    for a in args:
        flat += [a] if _isnum(a) else list(a) if isinstance(a, tuple) else []
    if State.play is None:
        State.rec.append((name, flat))
        return args
    (na, a), (nb, b) = (tp[State.i] for tp in State.play)
    assert na == nb == name and len(a) == len(b) == len(flat), (State.i, na, nb, name, a, b)
    State.i += 1
    mix = iter([x + (y - x) * State.t for x, y in zip(a, b)])
    return [next(mix) if _isnum(v) else tuple(next(mix) for _ in v) if isinstance(v, tuple) else v for v in args]


def _wrap(name):
    fn = getattr(geom, name)

    def call(*args, **kw):
        keys = sorted(kw)
        vals = _nums(name, list(args) + [kw[k] for k in keys])
        return fn(*vals[:len(args)], **dict(zip(keys, vals[len(args):])))
    return call


for _n in ("disc", "flip", "move", "oval", "path", "poly", "rect", "rot180", "scale", "soften", "stroke", "xf"):
    globals()[_n] = _wrap(_n)


def glyph(name, shapes, lsb, rsb, width, r, r_in, raw):
    lsb, rsb, width, r, r_in = _nums("g:" + name, [lsb, rsb, width, r, r_in])
    shape = union(*shapes)
    State.glyphs[name] = (shape if raw else geom.soften(shape, r, r_in), lsb, rsb, width)


def accents(marks, lift, pads):
    """Precomposed letters; each keeps its base letter's spacing."""
    lift, dot, pad_i, pad_cap_i = _nums("accents", [lift, *pads])
    G = State.glyphs

    def acc(name, base, mark, dx=0, dy=None, pad=0):
        shp = G[base][0]
        x0, _, x1, _ = geom.bounds(shp)
        if dy is None:
            dy = lift if base[0].isupper() and mark != "cedilla" else 0
        m = geom.move(marks[mark], (x0 + x1) / 2 + dx, dy)
        State.accented[name] = (union(shp, m) if mark == "cedilla" else shp + m, base, pad)

    acc("Ccedilla", "C", "cedilla", 26)
    acc("ccedilla", "c", "cedilla", 20)
    acc("Scedilla", "S", "cedilla", 6)
    acc("scedilla", "s", "cedilla", 4)
    acc("Gbreve", "G", "breve", 14)
    acc("gbreve", "g", "breve", 0)
    acc("Idotaccent", "I", "dotaccent", 0, dot)
    acc("Idotaccent.ss01", "I", "leaf", 0, 0)
    for b in "OUAE":
        acc(b + "dieresis", b, "dieresis")
    for b in "ouae":
        acc(b + "dieresis", b, "dieresis")
    for b in "AIUEO":
        acc(b + "circumflex", b, "circumflex", pad=pad_cap_i if b == "I" else 0)
    for b in "aueo":
        acc(b + "circumflex", b, "circumflex")
    acc("icircumflex", "dotlessi", "circumflex", pad=pad_i)
    acc("Eacute", "E", "acute")
    acc("eacute", "e", "acute")


def _run(module, play=None, t=None):
    State.rec, State.play, State.i, State.t = [], play, 0, t
    State.glyphs, State.accented = {}, {}
    sys.modules.pop(module, None)
    importlib.import_module(module)
    return State.rec, State.glyphs, State.accented


def instance(t):
    """Glyphs at t = 0 (Regular master) .. 1 (Display master)."""
    if t == 0:
        return _run("master_regular")[1:]
    if t == 1:
        return _run("master_display")[1:]
    tapes = [_run(m)[0] for m in ("master_regular", "master_display")]
    out = _run("master_display", tapes, t)[1:]
    assert State.i == len(tapes[0]) == len(tapes[1]), "masters are out of step"
    return out
