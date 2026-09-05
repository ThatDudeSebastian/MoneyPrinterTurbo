"""16:9 long form: why a fan heats the room but cools you.

Replaces the lost original, whose scene file was gone and which had a factual
error burned into the picture ("more than the resting heat loss through skin";
it is about four fifths of it). Both the claim and the "current becomes heat"
slip are fixed in data/raw/2_script.txt, which `review.py` passes clean.

Anchors are cue INDICES, not seconds - see kit.CueScene. The narration for this
video has already been regenerated once; hardcoded floats would not have survived
that.

Geometry primitives come from fan_short. That module pins config.frame_width for
9:16 at import time, so the frame is re-derived for 16:9 immediately after - the
trap documented in PLAYBOOK section 4.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from manim import *                                          # noqa: E402
from fan_short import (fan_unit, bearing, heat_wiggles,       # noqa: E402
                       vel_arrows, swap, ACC, HOT, MUTED, OK)
from kit import CueScene, assert_monotone                     # noqa: E402
from config import RAW                                        # noqa: E402

# fan_short pinned 4.5 for 9:16 on import. Re-derive from the pixel aspect.
config.frame_height = 8.0
config.frame_width = 8.0 * config.pixel_width / config.pixel_height
config.background_color = "#0B0F14"

TITLE_Y = 3.25
LEFT_X = -3.55          # diagram column
RIGHT_X = 3.45          # formula column
CAP_Y = -3.05           # one-line caption, full width
SAFE_W = 12.8
COL_W = 6.20


def fit(mob, w=SAFE_W):
    if mob.width > w:
        mob.scale_to_fit_width(w)
    return mob


def lab(txt, size=30, color=MUTED, w=COL_W, **kw):
    return fit(Text(txt, font_size=size, color=color, **kw), w)


def form(tex, size=44, color=WHITE, w=COL_W):
    return fit(MathTex(tex, font_size=size, color=color), w)


def room(w=4.4, h=2.9, center=ORIGIN):
    """A room as a plain outlined box - the 'sealed room' the claim depends on."""
    return Rectangle(width=w, height=h, color=MUTED, stroke_width=4,
                     fill_opacity=1, fill_color="#0E141B").move_to(center)


def thermometer(center, h=1.9):
    """Bulb + stem + a mercury column that a ValueTracker can drive."""
    stem = RoundedRectangle(width=0.26, height=h, corner_radius=0.13,
                            color=MUTED, stroke_width=3,
                            fill_opacity=1, fill_color="#0E141B").move_to(center)
    bulb = Circle(radius=0.26, color=MUTED, stroke_width=3,
                  fill_opacity=1, fill_color=HOT).move_to(
                      center + DOWN * (h / 2 + 0.10))
    return VGroup(stem, bulb), stem


class FanLong(CueScene):
    SRT = RAW / "2_narration.srt"

    def construct(self):
        self.b1_hook()
        self.b2_motor()
        self.b3_air()
        self.b4_balance()
        self.b5_people()
        self.b6_boundary()
        self.b7_evap()
        self.b8_close()
        self.at(self.narration_end())
        self.wait(0.6)

    # ---------- 1-6: the claim ----------
    def b1_hook(self):
        head = lab("A fan cannot cool a sealed room", 40, WHITE, SAFE_W)
        head.move_to([0, TITLE_Y, 0])
        # centred, not in the left column: nothing shares this beat, and a
        # half-empty opening frame is where viewers leave
        box = room(7.8, 4.05, [0, 0.10, 0])
        fan, blades, axis = fan_unit(R=0.85, center=[-2.05, -0.25, 0])

        therm, stem = thermometer([1.45, 0.30, 0], h=2.3)
        temp = ValueTracker(22.0)
        base = stem.get_bottom()[1] + 0.10          # column grows up from the bulb

        def column():
            h = 0.30 + (temp.get_value() - 22.0) * 2.6
            bar = Rectangle(width=0.13, height=max(0.05, h), color=HOT,
                            fill_opacity=1, stroke_width=0)
            # move_to on the midpoint, so the bottom stays pinned as it grows
            return bar.move_to([stem.get_x(), base + max(0.05, h) / 2, 0])

        mercury = always_redraw(column)

        readout = always_redraw(lambda: VGroup(
            DecimalNumber(temp.get_value(), num_decimal_places=1, font_size=40,
                          color=HOT),
            MathTex(r"^\circ\mathrm{C}", font_size=32, color=MUTED),
        ).arrange(RIGHT, buff=0.10).move_to([2.90, 0.30, 0]))

        self.play_cue(1, FadeIn(head), FadeIn(box), FadeIn(fan), run_time=0.7)
        spin(blades, axis, 3.0)
        self.play_cue(2, FadeIn(therm), FadeIn(mercury), FadeIn(readout),
                      run_time=0.5)

        cap = lab("sealed room, fan running", 28, MUTED, SAFE_W).move_to([0, CAP_Y, 0])
        self.play_cue(3, FadeIn(cap), run_time=0.4)
        rise = lab("it rises", 34, HOT, SAFE_W).move_to([0, CAP_Y, 0])
        self.play_cue(4, swap(cap, rise), temp.animate.set_value(22.6), run_time=1.0)

        inside = lab("so look inside", 30, ACC, SAFE_W).move_to([0, CAP_Y, 0])
        self.play_cue(5, swap(rise, inside), run_time=0.4)
        # clear on the cue the NEXT beat opens on, not the one before it -
        # clearing early leaves the whole of that cue on a black frame
        self.clear_cue(7, head, box, fan, therm, mercury, readout, inside,
                       run_time=0.45)
        blades.clear_updaters()

    # ---------- 7-14: the motor ----------
    def b2_motor(self):
        head = lab("Inside: an electric motor", 40, WHITE, SAFE_W)
        head.move_to([0, TITLE_Y, 0])
        C = np.array([LEFT_X, 0.30, 0.0])

        stator = Annulus(inner_radius=1.05, outer_radius=1.60, color="#1B2430",
                         fill_opacity=1, stroke_color=MUTED, stroke_width=3)
        coils = VGroup(*[
            Rectangle(width=0.34, height=0.44, color="#C9762F", fill_opacity=0.9,
                      stroke_width=0).move_to(UP * 1.33).rotate(i * TAU / 8,
                                                                about_point=ORIGIN)
            for i in range(8)])
        rotor = Circle(radius=0.85, color=MUTED, stroke_width=3,
                       fill_opacity=1, fill_color="#16202B")
        bars = VGroup(*[Line(UP * 0.51, UP * 0.78, color=MUTED, stroke_width=3)
                        .rotate(i * TAU / 10, about_point=ORIGIN) for i in range(10)])
        bars[0].set_color(ACC)          # 10 identical bars give no sense of direction
        brg, brg_shaft, brg_balls = bearing(r_out=0.46, r_in=0.19)
        motor = VGroup(stator, coils, rotor, bars, brg).shift(C)
        rotor_grp = VGroup(rotor, bars, brg_shaft)

        self.play_cue(7, FadeIn(head), FadeIn(motor), run_time=0.7)
        omega = ValueTracker(0.0)       # attach at 0: nothing turns during the FadeIn
        rotor_grp.add_updater(
            lambda m, dt: m.rotate(-dt * omega.get_value(), about_point=C))
        brg_balls.add_updater(
            lambda m, dt: m.rotate(-dt * omega.get_value() * 0.5, about_point=C))

        arcs = VGroup(*[Arc(radius=1.85, start_angle=i * TAU / 3, angle=0.9,
                            color=ACC, stroke_width=5, arc_center=C)
                        .add_tip(tip_length=0.18) for i in range(3)])
        cap = lab("stator current makes a rotating field", 28).move_to([0, CAP_Y, 0])
        self.play_cue(8, Create(arcs), FadeIn(cap), run_time=0.7)
        self.play_cue(9, omega.animate.set_value(2.2), run_time=1.4,
                      rate_func=rate_functions.ease_out_sine)

        imperfect = lab("but no motor is perfect", 30, HOT).move_to([0, CAP_Y, 0])
        self.play_cue(10, FadeOut(arcs), swap(cap, imperfect), run_time=0.5)

        wig = heat_wiggles([0, 0, 0], n=6, w=2.6).scale(1.7).set_stroke(width=7)
        wig.next_to(motor, UP, buff=0.18)
        self.play_cue(11, coils.animate.set_color(HOT),
                      LaggedStart(*[Create(w) for w in wig], lag_ratio=0.12),
                      run_time=0.8)

        loss = form(r"P_{\text{loss}} = I^{2}R", 60, HOT).move_to([RIGHT_X, 1.30, 0])
        self.play_cue(12, Write(loss), run_time=0.7)

        # efficiency bar: what actually reaches the shaft
        bar_bg = Rectangle(width=4.6, height=0.52, color=MUTED, stroke_width=3,
                           fill_opacity=1, fill_color="#16202B")
        bar_bg.move_to([RIGHT_X, -0.55, 0])
        shaft_part = Rectangle(width=4.6 * 0.42, height=0.52, color=ACC,
                               fill_opacity=0.85, stroke_width=0)
        shaft_part.align_to(bar_bg, LEFT).set_y(bar_bg.get_y())
        keys = fit(VGroup(lab("to the shaft", 24, ACC), lab("to heat", 24, HOT))
                   .arrange(RIGHT, buff=1.30), 4.6).next_to(bar_bg, DOWN, buff=0.22)
        self.play_cue(13, FadeIn(bar_bg), FadeIn(keys), run_time=0.5)
        self.play_cue(14, GrowFromEdge(shaft_part, LEFT), run_time=0.9)

        self.at_cue(16)
        rotor_grp.clear_updaters()
        brg_balls.clear_updaters()
        self.clear_cue(16, head, motor, wig, imperfect, loss, bar_bg, shaft_part,
                       keys, run_time=0.45)

    # ---------- 15-23: where the shaft power goes ----------
    def b3_air(self):
        head = lab("Where the shaft power goes", 40, WHITE, SAFE_W)
        head.move_to([0, TITLE_Y, 0])
        fan, blades, axis = fan_unit(R=0.95, center=[LEFT_X - 1.60, 0.70, 0],
                                     with_stand=False)
        stream = VGroup(*[
            Arrow(start=[LEFT_X - 0.45, 0.70 + dy, 0], end=[LEFT_X + 3.10, 0.70 + dy, 0],
                  buff=0, color=ACC, stroke_width=4,
                  max_tip_length_to_length_ratio=0.09)
            for dy in (-0.62, 0.0, 0.62)])
        self.play_cue(16, FadeIn(head), FadeIn(fan), run_time=0.5)
        spin(blades, axis, 4.5)
        self.play_cue(17, LaggedStart(*[GrowArrow(a) for a in stream],
                                      lag_ratio=0.18), run_time=0.7)

        ke = form(r"E_{k} = \tfrac{1}{2}\,m v^{2}", 58, ACC).move_to([RIGHT_X, 1.35, 0])
        cap = lab("moving air carries kinetic energy", 28, MUTED, SAFE_W)
        cap.move_to([0, CAP_Y, 0])
        self.play_cue(18, Write(ke), FadeIn(cap), run_time=0.7)

        cant = lab("but air cannot store it", 30, HOT, SAFE_W).move_to([0, CAP_Y, 0])
        self.play_cue(19, swap(cap, cant), run_time=0.4)

        blades.clear_updaters()
        wall = Line([LEFT_X - 2.30, -1.55, 0], [LEFT_X + 2.30, -1.55, 0],
                    color=MUTED, stroke_width=6)
        hatch = VGroup(*[Line([x, -1.55, 0], [x - 0.16, -1.78, 0], color=MUTED,
                              stroke_width=2, stroke_opacity=0.6)
                         for x in np.arange(LEFT_X - 2.15, LEFT_X + 2.35, 0.28)])
        prof = vel_arrows(1.05, -1.55, x0=LEFT_X - 2.05, span=1.75, n=7, umax=2.6)
        grad = form(r"\frac{du}{dy}", 46, ACC, 2.2).move_to([LEFT_X + 2.70, -0.45, 0])
        # the profile arrives WITH the wall; a bare hatch line is a dead frame
        self.play_cue(20, FadeOut(fan), FadeOut(stream),
                      Create(wall), Create(hatch),
                      LaggedStart(*[GrowArrow(a) for a in prof], lag_ratio=0.08),
                      run_time=0.9)
        self.play_cue(21, Write(grad), FadeOut(ke), run_time=0.7)

        shear = lab("it shears against every surface", 28, MUTED, SAFE_W)
        shear.move_to([0, CAP_Y, 0])
        self.play_cue(22, swap(cant, shear), run_time=0.4)

        phi = form(r"\Phi = \mu\left(\frac{du}{dy}\right)^{2}", 54, HOT)
        phi.move_to([RIGHT_X, 1.20, 0])
        wig = heat_wiggles([0, 0, 0], n=6, w=3.0).scale(1.7).set_stroke(width=7)
        wig.move_to([RIGHT_X, -0.60, 0])
        self.play_cue(23, Write(phi),
                      LaggedStart(*[Create(w) for w in wig], lag_ratio=0.10),
                      run_time=0.9)
        self.clear_cue(25, head, wall, hatch, prof, grad, shear, phi, wig,
                       run_time=0.45)

    # ---------- 24-26: the balance ----------
    def b4_balance(self):
        head = lab("The balance is exact", 40, WHITE, SAFE_W).move_to([0, TITLE_Y, 0])
        bal = form(r"P_{\text{elec}} = \dot{Q}_{\text{heat}}", 84, WHITE, 9.0)
        bal.move_to([0, 1.15, 0])
        self.play_cue(25, FadeIn(head), Write(bal), run_time=0.9)

        row = fit(VGroup(
            lab("50 W in", 40, ACC, 4.0),
            Arrow(ORIGIN, RIGHT * 1.1, buff=0, color=MUTED, stroke_width=6,
                  max_tip_length_to_length_ratio=0.30),
            lab("50 W of heat", 40, HOT, 5.0),
        ).arrange(RIGHT, buff=0.45), 9.5).move_to([0, -0.85, 0])
        heater = lab("a 50 W fan is a 50 W heater", 34, HOT, SAFE_W)
        heater.move_to([0, CAP_Y, 0])
        self.play_cue(26, FadeIn(row[0]), GrowArrow(row[1]), FadeIn(row[2]),
                      FadeIn(heater), run_time=0.7)
        self.clear_cue(27, head, bal, row, heater, run_time=0.5)

    # ---------- 27-29: rooms vs people ----------
    def b5_people(self):
        head = lab("So why does it feel good?", 40, WHITE, SAFE_W)
        head.move_to([0, TITLE_Y, 0])
        box = room(4.6, 2.9, [LEFT_X - 0.40, 0.35, 0])
        small_fan, blades, axis = fan_unit(R=0.42, center=[LEFT_X - 0.40, 0.20, 0])
        empty = lab("empty room", 26, MUTED, 4.4).next_to(box, UP, buff=0.22)
        dt = form(r"\Delta T > 0", 42, HOT, 3.0).next_to(box, DOWN, buff=0.30)
        # room comes in WITH the title - the title alone left a bare frame
        self.play_cue(27, FadeIn(head), FadeIn(box), FadeIn(small_fan),
                      run_time=0.6)
        spin(blades, axis, 3.2)
        self.play_cue(28, FadeIn(empty), FadeIn(dt), run_time=0.6)

        body = VGroup(
            Circle(radius=0.42, color="#C98C6B", fill_opacity=1, stroke_width=0),
            RoundedRectangle(width=1.25, height=1.75, corner_radius=0.30,
                             color="#C98C6B", fill_opacity=1, stroke_width=0)
            .shift(DOWN * 1.20),
        ).move_to([RIGHT_X + 0.20, 0.55, 0])
        flow = VGroup(*[Arrow([RIGHT_X + 1.10, 0.55 + dy, 0],
                              [RIGHT_X + 2.45, 0.55 + dy, 0], buff=0, color=OK,
                              stroke_width=5, max_tip_length_to_length_ratio=0.25)
                        for dy in (-0.45, 0.10, 0.65)])
        cools = lab("it cools PEOPLE, not ROOMS", 36, OK, SAFE_W).move_to([0, CAP_Y, 0])
        self.play_cue(29, FadeIn(body),
                      LaggedStart(*[GrowArrow(a) for a in flow], lag_ratio=0.15),
                      FadeIn(cools), run_time=0.8)
        self.at_cue(30)
        blades.clear_updaters()
        self.clear_cue(30, head, box, small_fan, empty, dt, body, flow, cools,
                       run_time=0.5)

    # ---------- 30-47: the boundary layer ----------
    def b6_boundary(self):
        head = lab("The boundary layer", 40, WHITE, SAFE_W).move_to([0, TITLE_Y, 0])
        y0 = -0.35
        skin = Rectangle(width=6.4, height=0.62, color="#C98C6B", fill_opacity=1,
                         stroke_width=0).move_to([LEFT_X, y0 - 0.31, 0])
        skin_lbl = lab("skin, 34 C", 24, "#2A1C14", 5.0).move_to(skin.get_center())
        film = Rectangle(width=6.4, height=1.15, color="#2C4152", fill_opacity=0.55,
                         stroke_color=ACC, stroke_width=2)
        film.next_to(skin, UP, buff=0)
        film_lbl = lab("still, humid film", 24, ACC, 5.0).move_to(film.get_center())

        self.play_cue(30, FadeIn(head), FadeIn(skin), FadeIn(skin_lbl), run_time=0.5)
        self.play_cue(31, FadeIn(film), run_time=0.4)
        self.play_cue(33, FadeIn(film_lbl), run_time=0.4)

        qarr = VGroup(*[Arrow([x, y0 + 0.10, 0], [x, y0 + 1.55, 0], buff=0, color=HOT,
                              stroke_width=5, max_tip_length_to_length_ratio=0.22)
                        for x in (LEFT_X - 1.9, LEFT_X, LEFT_X + 1.9)])
        self.play_cue(34, FadeOut(film_lbl),
                      LaggedStart(*[GrowArrow(a) for a in qarr], lag_ratio=0.15),
                      run_time=0.8)

        eq = form(r"\dot{Q} = h\,A\,\Delta T", 62, WHITE, 6.0)
        eq.move_to([RIGHT_X, 1.45, 0])
        self.play_cue(35, Write(eq), run_time=0.8)
        self.play_cue(39, eq.animate.set_color_by_tex("h", ACC), run_time=0.5)

        htrack = ValueTracker(5.0)
        hval = always_redraw(lambda: VGroup(
            MathTex("h =", font_size=52, color=WHITE),
            DecimalNumber(htrack.get_value(), num_decimal_places=0, font_size=60,
                          color=ACC),
            MathTex(r"\mathrm{W/m^2K}", font_size=36, color=MUTED),
        ).arrange(RIGHT, buff=0.18).move_to([RIGHT_X, -0.35, 0]))
        still = lab("still air", 30, MUTED, SAFE_W).move_to([0, CAP_Y, 0])
        self.play_cue(40, FadeOut(qarr), FadeIn(hval), FadeIn(still), run_time=0.6)

        prof = vel_arrows(1.20, y0 + 0.62, x0=LEFT_X - 3.05, span=1.30, n=6, umax=2.2)
        blow = lab("3 m/s across the skin", 30, ACC, SAFE_W).move_to([0, CAP_Y, 0])
        self.play_cue(42, swap(still, blow),
                      LaggedStart(*[GrowArrow(a) for a in prof], lag_ratio=0.10),
                      run_time=0.8)

        thin = film.copy().stretch_to_fit_height(0.44)
        thin.next_to(skin, UP, buff=0)
        self.play_cue(43, Transform(film, thin),
                      Transform(prof, vel_arrows(0.48, y0 + 0.62, x0=LEFT_X - 3.05,
                                                 span=1.30, n=6, umax=2.2)),
                      htrack.animate.set_value(30.0), run_time=1.6)

        six = lab("6x the heat flow, same skin, same room", 34, OK, SAFE_W)
        six.move_to([0, CAP_Y, 0])
        self.play_cue(47, swap(blow, six), run_time=0.5)
        self.clear_cue(48, head, skin, skin_lbl, film, prof, eq, hval, six,
                       run_time=0.5)

    # ---------- 48-57: evaporation ----------
    def b7_evap(self):
        head = lab("The larger effect: evaporation", 40, WHITE, SAFE_W)
        head.move_to([0, TITLE_Y, 0])
        skin = Rectangle(width=6.4, height=0.62, color="#C98C6B", fill_opacity=1,
                         stroke_width=0).move_to([LEFT_X, -0.95, 0])
        self.play_cue(48, FadeIn(head), FadeIn(skin), run_time=0.5)

        drops = VGroup(*[VGroup(Dot(radius=0.11, color=ACC),
                                Dot(radius=0.07, color=ACC).shift(UP * 0.30),
                                Dot(radius=0.045, color=ACC).shift(UP * 0.54))
                         .move_to([LEFT_X - 2.4 + i * 1.2, 0.05, 0]) for i in range(5)])
        self.play_cue(49, LaggedStart(*[FadeIn(d, shift=UP * 0.6) for d in drops],
                                      lag_ratio=0.16), run_time=0.9)

        eq = form(r"\dot{Q} = \dot{m}\,h_{fg}", 62, WHITE, 6.0)
        eq.move_to([RIGHT_X, 1.45, 0])
        self.play_cue(50, Write(eq), run_time=0.8)

        hfg = form(r"h_{fg} \approx 2.4\ \mathrm{MJ/kg}", 46, ACC, 6.0)
        hfg.move_to([RIGHT_X, 0.30, 0])
        self.play_cue(54, FadeIn(hfg), run_time=0.5)

        res = fit(VGroup(
            form(r"0.1\ \mathrm{L/h} \times 2.4\ \mathrm{MJ/kg} \approx 67\ \mathrm{W}",
                 44, OK, 6.4),
            lab("about four fifths of resting skin heat loss", 26, MUTED, 6.4),
        ).arrange(DOWN, buff=0.22), 6.4).move_to([RIGHT_X, -1.15, 0])
        self.play_cue(55, FadeIn(res, shift=UP * 0.18), run_time=0.7)

        sweep = lab("moving air keeps the evaporation running", 30, ACC, SAFE_W)
        sweep.move_to([0, CAP_Y, 0])
        self.play_cue(57, FadeIn(sweep), run_time=0.5)
        self.clear_cue(58, head, skin, drops, eq, hfg, res, sweep, run_time=0.5)

    # ---------- 58-61: close ----------
    def b8_close(self):
        fan, blades, axis = fan_unit(R=1.15, center=[LEFT_X, 0.25, 0])
        line1 = form(r"P_{\text{elec}} = \dot{Q}_{\text{heat}}", 66, HOT, 6.2)
        line1.move_to([RIGHT_X, 1.35, 0])
        self.play_cue(58, FadeIn(fan), Write(line1), run_time=0.8)
        spin(blades, axis, 4.0)

        l2 = fit(VGroup(
            lab("It heats the room.", 40, HOT, 6.4),
            lab("It just cools YOU faster.", 40, OK, 6.4),
        ).arrange(DOWN, buff=0.24), 6.4).move_to([RIGHT_X, -0.75, 0])
        self.play_cue(60, FadeIn(l2, shift=UP * 0.18), run_time=0.7)

        kicker = lab("a small heater with excellent marketing", 32, MUTED, SAFE_W)
        kicker.move_to([0, CAP_Y, 0])
        self.play_cue(61, FadeIn(kicker), run_time=0.6)


def spin(blades, axis, speed):
    """Spin about a fixed coordinate, never a recomputed centre."""
    blades.add_updater(lambda m, dt: m.rotate(-dt * speed, about_point=axis))


def _selfcheck():
    marks = assert_monotone(__file__, FanLong.SRT)
    cues = len(read_cues(FanLong.SRT))
    print(f"selfcheck ok - {len(marks)} cue anchors monotone over {cues} cues")


if __name__ == "__main__":
    from kit import read_cues
    _selfcheck()
