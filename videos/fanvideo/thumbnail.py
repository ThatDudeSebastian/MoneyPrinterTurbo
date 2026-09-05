"""Thumbnails for the fan video, built from fan_short's own primitives.

Two scenes, because the Short and the 16:9 long-form need different crops:

    ThumbShort  1080x1920  the Short (channel grid / Shorts shelf show it portrait)
    ThumbWide   1280x720   the long-form upload

Manim renders a still with -s, so this is seconds, not a render. See build_thumbs.sh.

Kept deliberately blunt: a thumbnail is read at ~200 px wide on a phone, so it
gets one claim in two words, one recognisable object, and one equation to make
the claim look earned. Anything more is invisible at that size.

Nothing here is hand-placed. The first cut put the heat wiggles at a fixed y and
they ran straight through the word HEATER in one crop and off the frame edge in
the other - the same collision the video shipped five of. Everything is anchored
to another element's bounding box, and `python thumbnail.py` asserts no two
elements overlap and nothing leaves the frame.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))

from manim import *
from fan_short import fan_unit, heat_wiggles, label, formula, fit, ACC, HOT

BG = "#0B0F14"
EQ = r"P_{\text{elec}} = \dot{Q}_{\text{heat}}"

# fan_short pins frame_width=4.5 for 9:16 at import time, which would squash the
# 16:9 scene. -r is already parsed into config by the time this module is
# imported, so derive the frame from the actual pixel aspect and both are right.
config.frame_height = 8.0
config.frame_width = 8.0 * config.pixel_width / config.pixel_height
config.background_color = BG


def _fan(R, center):
    fan, blades, axis = fan_unit(R=R, center=center)
    blades.rotate(18 * DEGREES, about_point=axis)   # off the 5-fold symmetry axis
    return fan


def _wiggles_over(fan, w, scale, stroke, buff=0.14):
    """Heat rising off the guard - anchored to the fan, never a fixed y."""
    wig = heat_wiggles([0, 0, 0], n=6, w=w).scale(scale).set_stroke(width=stroke)
    return wig.next_to(fan, UP, buff=buff)


def _claim(head_size, word_size, w):
    return fit(VGroup(
        label("YOUR FAN IS A", head_size, WHITE, w=w),
        label("HEATER", word_size, HOT, w=w),
    ).arrange(DOWN, buff=0.08), w)


def layout_short():
    claim = _claim(44, 112, 4.15).to_edge(UP, buff=0.30)
    eq = formula(EQ, 60, ACC, w=4.00).to_edge(DOWN, buff=0.40)
    R, wig_h = 1.24, 0.80
    # fan_unit spans [c - 1.5R, c + R] (the stand hangs below the hub), and the
    # wiggles ride on top of that - so solve for the centre that fits both.
    lo = eq.get_top()[1] + 0.28 + 1.5 * R
    hi = claim.get_bottom()[1] - 0.20 - wig_h - R
    fan = _fan(R, [0, (lo + hi) / 2, 0])
    return [claim, _wiggles_over(fan, 2.5, 1.20, 7), fan, eq]


def layout_wide():
    R = 1.72
    fan = _fan(R, [-3.75, -0.55, 0])
    wig = _wiggles_over(fan, 2.9, 1.35, 8)
    right = VGroup(_claim(52, 132, 6.9), formula(EQ, 66, ACC, w=6.9)) \
        .arrange(DOWN, buff=0.55).move_to([3.05, 0.0, 0])
    return [right, wig, fan]


class ThumbShort(Scene):
    def construct(self):
        self.add(*layout_short())


class ThumbWide(Scene):
    def construct(self):
        self.add(*layout_wide())


def _check(parts, name, margin=0.10):
    """No element leaves the frame, no two elements overlap."""
    xl, yl = config.frame_width / 2, config.frame_height / 2
    for m in parts:
        assert m.get_left()[0] >= -xl - 1e-6 and m.get_right()[0] <= xl + 1e-6, \
            f"{name}: element runs off the side ({m.get_left()[0]:.2f}..{m.get_right()[0]:.2f})"
        assert m.get_bottom()[1] >= -yl - 1e-6 and m.get_top()[1] <= yl + 1e-6, \
            f"{name}: element runs off top/bottom ({m.get_bottom()[1]:.2f}..{m.get_top()[1]:.2f})"
    for i, a in enumerate(parts):
        for b in parts[i + 1:]:
            overlap_x = min(a.get_right()[0], b.get_right()[0]) - max(a.get_left()[0], b.get_left()[0])
            overlap_y = min(a.get_top()[1], b.get_top()[1]) - max(a.get_bottom()[1], b.get_bottom()[1])
            assert overlap_x < margin or overlap_y < margin, \
                f"{name}: two elements collide by {overlap_x:.2f} x {overlap_y:.2f}"
    print(f"{name}: ok - {len(parts)} elements, in frame, no collisions")


if __name__ == "__main__":
    config.frame_width = 4.5                      # 9:16
    _check(layout_short(), "ThumbShort")
    config.frame_width = 8.0 * 1280 / 720         # 16:9
    _check(layout_wide(), "ThumbWide")
