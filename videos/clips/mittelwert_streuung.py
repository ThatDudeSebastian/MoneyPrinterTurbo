"""From n samples to a bar with an error bar: mean, standard deviation, bar.

    manim render -qh mittelwert_streuung.py MittelwertStreuung      # 1080p60
    python mittelwert_streuung.py                                   # check the numbers only

Every number on screen is computed from DATA, so changing the samples changes
the whole animation consistently. German labels, decimal comma.

Beats:
  1  n samples appear on a value axis and in a table
  2  mean: formula, then the line at x-bar
  3  deviations x_i - x-bar as segments, sum of squares, s with n-1
  4  the segments fold into the +-s band
  5  the bar grows to x-bar, the error bar spans +-s, the samples fade
  6  the caveat: this bar shows s, not the standard error s/sqrt(n)
"""
import math
import statistics

from manim import (DOWN, LEFT, RIGHT, UP, UL, Axes, Create, DashedLine, Dot, FadeIn,
                   FadeOut, GrowFromEdge, Line, MathTex, Rectangle, ReplacementTransform,
                   Scene, Text, VGroup, Write, config, LaggedStart)

DATA = [9.8, 13.1, 11.4, 15.2, 12.0, 8.9, 13.7, 11.9]
N = len(DATA)
MEAN = statistics.mean(DATA)
S = statistics.stdev(DATA)                      # sample standard deviation, n - 1
SQ = sum((x - MEAN) ** 2 for x in DATA)
SEM = S / math.sqrt(N)

BG, ACC, HOT, COLD, MUTED, BAR = "#0B0F14", "#4FC3F7", "#FF6B4A", "#7CE38B", "#8FA3B0", "#2E6F8E"
config.background_color = BG


PANEL_X = -0.6                                  # left edge of the text panel
PANEL_W = 7.4                                   # nothing in the panel wider than this


def fit(mob, w=PANEL_W):
    """The first cut ran three captions off the right edge; cap every panel item."""
    if mob.width > w:
        mob.scale_to_fit_width(w)
    return mob


def left(mob):
    return mob.align_to([PANEL_X, 0, 0], LEFT)


def de(x, d=1):
    """German decimal comma, as LaTeX ({,} keeps the spacing right)."""
    return f"{x:.{d}f}".replace(".", "{,}")


class MittelwertStreuung(Scene):
    def construct(self):
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 16, 4], x_length=4.2, y_length=6.4,
                  axis_config={"include_tip": False, "color": MUTED},
                  y_axis_config={"include_numbers": True, "font_size": 26},
                  x_axis_config={"include_ticks": False}).to_edge(LEFT, buff=0.9).shift(DOWN * 0.2)
        ylab = Text("Messwert", font_size=22, color=MUTED).next_to(ax.y_axis, UP, buff=0.15)
        title = left(Text(f"n = {N} Proben", font_size=36).to_edge(UP, buff=0.35))
        self.play(Create(ax), FadeIn(ylab), Write(title), run_time=1.2)

        # ---------- 1  samples: dots in one column (jittered) + table
        jitter = [-0.45, 0.35, -0.15, 0.5, 0.0, -0.35, 0.2, 0.45]
        cx = 2.0
        dots = VGroup(*[Dot(ax.c2p(cx + j, x), radius=0.075, color=ACC) for j, x in zip(jitter, DATA)])
        rows = VGroup(*[MathTex(rf"x_{{{i}}} = {de(x)}", font_size=30) for i, x in enumerate(DATA, 1)])
        rows.arrange_in_grid(rows=4, cols=2, col_alignments="ll", buff=(0.7, 0.2))
        left(rows.next_to(title, DOWN, buff=0.45))
        for d, r in zip(dots, rows):
            self.play(FadeIn(d, scale=0.5), FadeIn(r), run_time=0.28)
        self.wait(0.6)

        # ---------- 2  mean
        f_mean = MathTex(r"\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i",
                         rf"= \frac{{{de(sum(DATA))}}}{{{N}}} = {de(MEAN)}", font_size=40)
        left(fit(f_mean).next_to(rows, DOWN, buff=0.55))
        self.play(Write(f_mean[0]), run_time=1.2)
        self.play(Write(f_mean[1]), run_time=1.0)
        mline = DashedLine(ax.c2p(0.6, MEAN), ax.c2p(3.4, MEAN), color=ACC, dash_length=0.12)
        mlab = MathTex(rf"\bar{{x}} = {de(MEAN)}", font_size=30, color=ACC).next_to(mline, RIGHT, buff=0.15)
        self.play(Create(mline), FadeIn(mlab), run_time=1.0)
        self.wait(0.8)

        # ---------- 3  deviations and s
        segs = VGroup(*[Line(ax.c2p(cx + j, MEAN), ax.c2p(cx + j, x), stroke_width=4,
                             color=HOT if x > MEAN else COLD)
                        for j, x in zip(jitter, DATA)])
        f_dev = left(MathTex(r"x_i - \bar{x}", font_size=34).next_to(f_mean, DOWN, buff=0.45))
        self.play(LaggedStart(*[Create(s) for s in segs], lag_ratio=0.12), FadeIn(f_dev), run_time=1.6)
        f_s = MathTex(r"s = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n-1}}",
                      rf"= \sqrt{{\frac{{{de(SQ, 2)}}}{{{N - 1}}}}} = {de(S, 2)}", font_size=38)
        left(fit(f_s).move_to(f_dev, aligned_edge=UL))
        self.play(ReplacementTransform(f_dev, f_s[0]), run_time=1.2)
        self.play(Write(f_s[1]), run_time=1.2)
        note = left(fit(Text("n − 1 statt n: aus einer Stichprobe geschätzt (Bessel-Korrektur)",
                             font_size=20, color=MUTED)).next_to(f_s, DOWN, buff=0.25))
        self.play(FadeIn(note), run_time=0.6)
        self.wait(1.2)

        # ---------- 4  deviations fold into the +-s band
        band = Rectangle(width=ax.c2p(3.4, 0)[0] - ax.c2p(0.6, 0)[0],
                         height=ax.c2p(0, MEAN + S)[1] - ax.c2p(0, MEAN - S)[1],
                         stroke_width=0, fill_color=ACC, fill_opacity=0.18).move_to(ax.c2p(2.0, MEAN))
        blab = MathTex(rf"\bar{{x}} \pm s", font_size=30, color=ACC).next_to(band, RIGHT, buff=0.15).shift(UP * 0.55)
        # cross-fade: segments morphing into a rectangle read as noise in the draft
        self.play(FadeOut(segs), FadeIn(band), FadeIn(blab), run_time=1.4)
        self.wait(0.8)

        # ---------- 5  the bar
        bw = 1.0
        bar = Rectangle(width=ax.c2p(cx + bw / 2, 0)[0] - ax.c2p(cx - bw / 2, 0)[0],
                        height=ax.c2p(0, MEAN)[1] - ax.c2p(0, 0)[1],
                        stroke_color=ACC, stroke_width=2, fill_color=BAR, fill_opacity=0.85)
        bar.move_to(ax.c2p(cx, MEAN / 2))
        top, bot = ax.c2p(cx, MEAN + S), ax.c2p(cx, MEAN - S)
        cap = 0.22
        ebar = VGroup(Line(bot, top), Line(top + LEFT * cap, top + RIGHT * cap),
                      Line(bot + LEFT * cap, bot + RIGHT * cap)).set_stroke(color="#FFFFFF", width=4)
        self.play(dots.animate.set_opacity(0.25), FadeOut(mline), FadeOut(mlab), run_time=0.6)
        self.play(GrowFromEdge(bar, DOWN), run_time=1.2)
        # fade the band and draw the whisker - morphing a rectangle into three
        # lines tangled into a knot for half a second in the first cut
        self.play(FadeOut(band), FadeOut(blab), Create(ebar), run_time=1.2)
        self.bring_to_front(dots)
        res = MathTex(rf"{de(MEAN)} \pm {de(S)}", font_size=40).next_to(ebar, UP, buff=0.25)
        self.play(Write(res), run_time=0.8)
        self.wait(1.0)

        # ---------- 6  caveat: s is not the standard error
        warn = VGroup(
            Text("Der Balken zeigt ± s: die Streuung der Einzelwerte.", font_size=22),
            MathTex(rf"\text{{Standardfehler des Mittelwerts: }} s/\sqrt{{n}} = {de(SEM, 2)}",
                    font_size=30, color=MUTED),
            Text("Fehlerbalken immer beschriften.", font_size=22, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        left(fit(warn).to_edge(DOWN, buff=0.35))
        self.play(FadeOut(note), FadeIn(warn), run_time=1.0)
        self.wait(2.5)


if __name__ == "__main__":
    assert abs(MEAN * N - sum(DATA)) < 1e-9
    assert abs(S - math.sqrt(SQ / (N - 1))) < 1e-12
    print(f"n = {N}, sum = {sum(DATA):.2f}, mean = {MEAN:.3f}, SQ = {SQ:.3f}, "
          f"s = {S:.3f}, SEM = {SEM:.3f}")
