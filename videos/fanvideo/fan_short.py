"""9:16 technical Short: why a fan heats the room but cools you.

Every animation is anchored to a subtitle cue time from
storage/tasks/bbbbbbbb-.../subtitle.srt (87.40 s, 42 cues), so the visuals cannot
drift away from the narration the way padded sequential waits do.
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from manim import *
# names only - `import config` would shadow Manim's config object
from config import CARDS as CARDS_DIR

# Manim pins frame_width and grows frame_height for a tall aspect, which would
# squeeze an 8-unit layout into a band in the middle. Pin both.
config.frame_height = 8.0
config.frame_width = 4.5
config.background_color = "#0B0F14"

ACC = "#4FC3F7"
HOT = "#FF6B4A"
MUTED = "#8FA3B0"
OK = "#7CE38B"

TITLE_Y = 3.30          # headline band
CARD_Y = 1.20           # diagram / photo band
FORM_Y = -1.05          # formula band
CAP_Y = -2.05           # one-line caption band
SUB_TOP = -2.60         # burned-in subtitles live below this; keep the frame clear

SAFE_W = 3.95           # nothing wider than this


def fit(mob, w=SAFE_W):
    if mob.width > w:
        mob.scale_to_fit_width(w)
    return mob


def label(txt, size=30, color=MUTED, w=SAFE_W, **kw):
    return fit(Text(txt, font_size=size, color=color, **kw), w)


def formula(tex, size=40, color=WHITE, w=SAFE_W):
    return fit(MathTex(tex, font_size=size, color=color), w)


def photo(name, h=3.0):
    im = ImageMobject(str(CARDS_DIR / f"{name}.png"))
    im.height = h
    if im.width > SAFE_W:
        im.width = SAFE_W
    return im


def fan_unit(R=1.0, center=ORIGIN, blade_color=ACC, with_stand=True):
    """Fan with a real casing: guard ring, grille, spokes, blades, hub, stand.

    Returns (whole, blades, axis) where `axis` is the hub coordinate.

    Everything is built about ORIGIN and then SHIFTED, never `move_to`d: move_to
    centres a VGroup's *bounding box*, and the stand hangs below the guard, so
    move_to would put the bounding box on the mark and leave the hub somewhere
    else. Handing the pivot back as a plain coordinate also keeps `spin` off
    `.get_center()`, which drifts while a FadeIn is still scaling the group.
    """
    guard = Circle(radius=R, color=MUTED, stroke_width=7)
    grille = VGroup(*[
        Circle(radius=R * f, color=MUTED, stroke_width=1.5, stroke_opacity=0.40)
        for f in (0.34, 0.53, 0.72, 0.88)
    ])
    spokes = VGroup(*[
        Line(ORIGIN, UP * R * 0.97, color=MUTED, stroke_width=1.5, stroke_opacity=0.30)
        .rotate(i * TAU / 12, about_point=ORIGIN)
        for i in range(12)
    ])
    blades = VGroup(*[
        AnnularSector(inner_radius=0.20 * R, outer_radius=0.80 * R,
                      angle=52 * DEGREES, start_angle=i * TAU / 5,
                      color=blade_color, fill_opacity=0.85, stroke_width=0)
        for i in range(5)
    ])
    hub = VGroup(
        Circle(radius=0.17 * R, color=MUTED, fill_opacity=1, fill_color="#1B2430",
               stroke_width=3),
        Dot(ORIGIN, radius=0.045 * R, color=MUTED),
    )
    parts = [guard, grille, spokes, blades, hub]
    if with_stand:
        parts += [
            Line(DOWN * R * 0.96, DOWN * R * 1.42, color=MUTED, stroke_width=8),
            RoundedRectangle(width=R * 1.15, height=R * 0.15, corner_radius=0.05,
                             color=MUTED, stroke_width=5).move_to(DOWN * R * 1.50),
        ]
    axis = np.array(center, dtype=float)
    return VGroup(*parts).shift(axis), blades, axis


def bearing(center=ORIGIN, r_out=0.27, r_in=0.11, color=MUTED, key_color=ACC):
    """Shaft bearing: fixed outer race, inner race + keyway, balls in a cage.

    Returns (whole, shaft, balls). The shaft turns at rotor speed and the cage at
    half of it - the kinematics of equal race radii, and the reason this reads as
    a bearing instead of a decorated dot: two concentric things at visibly
    different rates.

    Sized for legibility, not realism: 6 fat balls with daylight between them beat
    a correct-looking 12 that smear into one grey ring at 1080 wide. The keyway is
    a notch ON the inner race edge, not a line through the middle - a mark at the
    rim is readable when it moves, a thin spoke is not.

    Built about ORIGIN and shifted by the caller, never `move_to`d - same trap as
    fan_unit.
    """
    r_cage = (r_out + r_in) / 2
    r_ball = (r_out - r_in) / 2
    race_out = Circle(radius=r_out, color=color, stroke_width=3)
    gap = Annulus(inner_radius=r_in, outer_radius=r_out, color="#0B0F14",
                  fill_opacity=1, stroke_width=0)
    balls = VGroup(*[
        Dot(RIGHT * r_cage, radius=r_ball * 0.80, color="#C7D3DB")
        .rotate(i * TAU / 6, about_point=ORIGIN) for i in range(6)
    ])
    race_in = Circle(radius=r_in, color=color, stroke_width=3,
                     fill_opacity=1, fill_color="#16202B")
    key = Rectangle(width=r_in * 0.55, height=r_in * 0.55, color=key_color,
                    fill_opacity=1, stroke_width=0).move_to(RIGHT * r_in)
    shaft = VGroup(race_in, key)
    return (VGroup(gap, race_out, balls, shaft).shift(np.array(center, dtype=float)),
            shaft, balls)


def spin(blades, axis, speed):
    """Spin the blades about a fixed coordinate, never a recomputed centre."""
    blades.add_updater(lambda m, dt: m.rotate(-dt * speed, about_point=axis))


def vel_arrows(delta, y0, x0=-1.55, span=1.35, n=7, color=ACC, umax=2.15):
    """Stacked velocity profile u(y) = U*min(1, y/delta) above a wall at y0.

    delta is the boundary-layer thickness in scene units; a smaller delta is a
    steeper du/dy at the wall, i.e. a larger h.
    """
    g = VGroup()
    for i in range(1, n + 1):
        y = i * span / n
        u = min(1.0, y / delta)
        g.add(Arrow(start=[x0, y0 + y, 0], end=[x0 + 0.12 + umax * u, y0 + y, 0],
                    buff=0, color=color, stroke_width=3.5,
                    max_tip_length_to_length_ratio=0.22,
                    max_stroke_width_to_length_ratio=10))
    return g


def swap(a, b, shift=0.08):
    """Crossfade one caption to the next.

    Deliberately NOT ReplacementTransform: morphing one word into another warps
    the glyphs through nonsense shapes mid-flight, which reads as machine
    generated. A crossfade just swaps them.
    """
    return AnimationGroup(FadeOut(a, shift=UP * shift), FadeIn(b, shift=UP * shift))


def heat_wiggles(anchor, n=4, w=0.9, color=HOT):
    """Little rising squiggles to read as 'this is dumping heat'."""
    g = VGroup()
    for i in range(n):
        x = anchor[0] - w / 2 + i * w / max(n - 1, 1)
        g.add(FunctionGraph(lambda t: 0.055 * np.sin(t * 9), x_range=[0, 0.62, 0.02],
                            color=color, stroke_width=3)
              .rotate(90 * DEGREES).move_to([x, anchor[1] + 0.31, 0]))
    return g


class FanShort(Scene):
    # ---------- cue-anchored timing ----------
    def setup(self):
        self.t = 0.0

    def wait_t(self, d):
        if d > 1e-3:
            self.wait(d)
            self.t += d

    def at(self, mark):
        self.wait_t(mark - self.t)

    def play_t(self, *anims, run_time=1.0, **kw):
        self.play(*anims, run_time=run_time, **kw)
        self.t += run_time

    def play_at(self, mark, *anims, run_time=1.0, **kw):
        self.at(mark)
        self.play_t(*anims, run_time=run_time, **kw)

    def clear_at(self, mark, *mobs, run_time=0.4):
        flat = [m for m in mobs if m is not None]
        if flat:
            self.play_at(mark, *[FadeOut(m) for m in flat], run_time=run_time)

    def construct(self):
        self.b1_hook()
        self.b2_motor()
        self.b3_air()
        self.b4_balance()
        self.b5_people()
        self.b6_boundary()
        self.b7_evap()
        self.b8_close()
        self.at(87.40)
        self.wait(0.6)

    # ---------- beat 1: 0.10 - 4.65 ----------
    def b1_hook(self):
        fan, blades, axis = fan_unit(R=0.95, center=[0, CARD_Y - 0.15, 0])
        spin(blades, axis, 3.2)

        title = fit(VGroup(
            label("YOUR FAN IS", 46, WHITE),
            label("HEATING", 62, HOT),
            label("THE ROOM", 46, WHITE),
        ).arrange(DOWN, buff=0.10), SAFE_W).move_to([0, TITLE_Y - 0.35, 0])

        cool = label("Not cooling it.", 34, MUTED).move_to([0, CAP_Y, 0])
        again = label("Heating it.", 38, HOT).move_to([0, CAP_Y, 0])

        self.play_at(0.10, FadeIn(fan), FadeIn(title, shift=UP * 0.12), run_time=0.8)
        self.play_at(2.61, FadeIn(cool, shift=UP * 0.15), run_time=0.4)
        self.play_at(3.79, swap(cool, again), run_time=0.4)
        self.clear_at(4.25, title, again)
        self.fan1 = (fan, blades, axis)

    # ---------- beat 2: 4.65 - 17.59  motor and I^2 R ----------
    def b2_motor(self):
        fan, blades, _axis = self.fan1
        head = label("Inside: an electric motor", 32, WHITE).move_to([0, TITLE_Y, 0])

        # cross-section: stator ring with coil bumps, rotor, shaft bearing
        stator = Annulus(inner_radius=0.62, outer_radius=0.95, color="#1B2430",
                         fill_opacity=1, stroke_color=MUTED, stroke_width=3)
        coils = VGroup(*[
            Rectangle(width=0.20, height=0.26, color="#C9762F", fill_opacity=0.9,
                      stroke_width=0)
            .move_to(UP * 0.785).rotate(i * TAU / 8, about_point=ORIGIN)
            for i in range(8)
        ])
        rotor = Circle(radius=0.50, color=MUTED, stroke_width=3,
                       fill_opacity=1, fill_color="#16202B")
        bars = VGroup(*[
            Line(UP * 0.30, UP * 0.46, color=MUTED, stroke_width=3)
            .rotate(i * TAU / 10, about_point=ORIGIN) for i in range(10)
        ])
        bars[0].set_color(ACC)          # 10 identical bars give no sense of direction
        brg, brg_shaft, brg_balls = bearing()
        MOTOR_C = np.array([0.0, CARD_Y, 0.0])
        motor = VGroup(stator, coils, rotor, bars, brg).shift(MOTOR_C)
        rotor_grp = VGroup(rotor, bars, brg_shaft)

        self.play_at(4.65, FadeIn(head), FadeOut(fan),
                     FadeIn(motor, scale=0.8), run_time=0.6)
        blades.clear_updaters()

        # One tracker drives both rates, so the motor can spin *up* instead of
        # snapping to speed. Attached at omega=0: nothing turns while the FadeIn
        # is still scaling the group, which is the rule that got broken before.
        omega = ValueTracker(0.0)
        rotor_grp.add_updater(lambda m, dt: m.rotate(-dt * omega.get_value(), about_point=MOTOR_C))
        brg_balls.add_updater(
            lambda m, dt: m.rotate(-dt * omega.get_value() * 0.5, about_point=MOTOR_C))

        cur = label("stator current drags the rotor", 27).move_to([0, CAP_Y, 0])
        # arc_center, not a move_to: three concentric arcs have a bounding box
        # that is not centred on them, so move_to would slide all three off-axis
        arc = VGroup(*[
            Arc(radius=1.12, start_angle=i * TAU / 3, angle=0.9, color=ACC,
                stroke_width=5, arc_center=MOTOR_C).add_tip(tip_length=0.13)
            for i in range(3)
        ])
        self.play_at(7.29, Create(arc), FadeIn(cur), run_time=0.7)
        self.play_at(8.20, omega.animate.set_value(2.4), run_time=1.6,
                     rate_func=rate_functions.ease_out_sine)

        # copper resists -> the windings themselves go hot
        resist = label("but copper resists", 30, HOT).move_to([0, CAP_Y, 0])
        self.play_at(11.29, FadeOut(arc), swap(cur, resist),
                     coils.animate.set_color(HOT), run_time=0.6)

        wig = heat_wiggles([0, CARD_Y + 0.95, 0], n=5, w=2.2)
        self.play_at(12.80, LaggedStart(*[Create(w) for w in wig], lag_ratio=0.15),
                     run_time=0.8)

        p_loss = formula(r"P_{\text{loss}} = I^{2}R", 46, HOT).move_to([0, FORM_Y, 0])
        self.play_at(15.90, Write(p_loss), run_time=0.7)
        self.at(17.10)                # stop the updaters only once the beat is over
        rotor_grp.clear_updaters()
        brg_balls.clear_updaters()
        self.clear_at(17.10, head, motor, wig, resist, run_time=0.45)
        self.p_loss = p_loss          # b3 drops it at 19.40

    # ---------- beat 3: 17.59 - 34.88  air, 1/2 m v^2, viscous dissipation ----------
    def b3_air(self):
        head = label("Where the power goes", 32, WHITE).move_to([0, TITLE_Y, 0])
        fan, blades, axis = fan_unit(R=0.55, center=[-1.45, CARD_Y + 0.25, 0],
                                     with_stand=False)
        spin(blades, axis, 5.0)

        stream = VGroup(*[
            Arrow(start=[-0.75, CARD_Y + 0.25 + dy, 0], end=[1.55, CARD_Y + 0.25 + dy, 0],
                  buff=0, color=ACC, stroke_width=3.5,
                  max_tip_length_to_length_ratio=0.12)
            for dy in (-0.45, 0.0, 0.45)
        ])
        self.play_at(17.59, FadeIn(head), FadeIn(fan), run_time=0.5)
        self.play_at(18.60, LaggedStart(*[GrowArrow(a) for a in stream], lag_ratio=0.2),
                     run_time=0.7)
        self.play_at(19.40, FadeOut(self.p_loss), run_time=0.5)

        ke = formula(r"E_{k} = \tfrac{1}{2}\,m v^{2}", 44, ACC).move_to([0, FORM_Y, 0])
        cap = label("moving air carries kinetic energy", 26).move_to([0, CAP_Y, 0])
        self.play_at(21.22, Write(ke), FadeIn(cap), run_time=0.7)

        cant = label("but air cannot store it", 28, HOT).move_to([0, CAP_Y, 0])
        self.play_at(25.17, swap(cap, cant), run_time=0.4)

        # velocity gradient at a wall
        blades.clear_updaters()
        wall = Line([-1.75, CARD_Y - 0.95, 0], [1.75, CARD_Y - 0.95, 0],
                    color=MUTED, stroke_width=6)
        hatch = VGroup(*[
            Line([x, CARD_Y - 0.95, 0], [x - 0.12, CARD_Y - 1.10, 0],
                 color=MUTED, stroke_width=2, stroke_opacity=0.6)
            for x in np.arange(-1.6, 1.8, 0.22)
        ])
        prof = vel_arrows(0.95, CARD_Y - 0.95)
        grad = formula(r"\frac{du}{dy}", 40, ACC).move_to([1.42, CARD_Y - 0.15, 0])
        self.play_at(26.67, FadeOut(fan), FadeOut(stream),
                     Create(wall), Create(hatch), run_time=0.5)
        self.play_at(27.40, LaggedStart(*[GrowArrow(a) for a in prof], lag_ratio=0.12),
                     Write(grad), run_time=0.8)
        self.play_at(28.70, FadeOut(ke), run_time=0.4)

        shear = label("it shears against every surface", 26).move_to([0, CAP_Y, 0])
        self.play_at(29.30, swap(cant, shear), run_time=0.4)

        phi = formula(r"\Phi = \mu\left(\frac{du}{dy}\right)^{2}", 40, HOT).move_to([0, FORM_Y, 0])
        wig = heat_wiggles([0, CARD_Y + 0.75, 0], n=5, w=2.2)
        self.play_at(30.70, Write(phi), run_time=0.6)
        self.play_at(32.10, LaggedStart(*[Create(w) for w in wig], lag_ratio=0.12),
                     run_time=0.7)
        allback = label("all of it becomes heat", 28, HOT).move_to([0, CAP_Y, 0])
        self.play_at(33.20, swap(shear, allback), run_time=0.4)
        self.clear_at(34.30, head, wall, hatch, prof, grad, wig, allback, run_time=0.45)
        self.phi = phi                # b4 swaps it out at 36.61

    # ---------- beat 4: 34.88 - 41.84  the energy balance ----------
    def b4_balance(self):
        head = label("The balance is exact", 32, WHITE).move_to([0, TITLE_Y, 0])
        bal = formula(r"P_{\text{elec}} = \dot{Q}_{\text{heat}}", 48, WHITE)
        bal.move_to([0, CARD_Y + 0.55, 0])
        self.play_at(34.88, FadeIn(head), Write(bal), run_time=0.7)

        pic = photo("card_fan", h=2.0).move_to([0, CARD_Y - 1.05, 0])
        # arranged as one row so the two labels cannot land on top of the arrow
        row = fit(VGroup(
            label("50 W in", 28, ACC),
            Arrow(ORIGIN, RIGHT * 0.6, buff=0, color=MUTED, stroke_width=4,
                  max_tip_length_to_length_ratio=0.30),
            label("50 W heat", 28, HOT),
        ).arrange(RIGHT, buff=0.20), SAFE_W).move_to([0, FORM_Y, 0])
        self.play_at(36.61, FadeOut(self.phi), FadeIn(pic), FadeIn(row[0]),
                     GrowArrow(row[1]), run_time=0.6)

        heater = label("a 50 W fan is a 50 W heater", 27, HOT).move_to([0, CAP_Y, 0])
        self.play_at(38.98, FadeIn(row[2]), FadeIn(heater), run_time=0.5)
        self.clear_at(41.20, head, bal, pic, row, heater, run_time=0.45)

    # ---------- beat 5: 41.84 - 46.45  it cools people ----------
    def b5_people(self):
        q = label("So why does it feel good?", 32, WHITE).move_to([0, TITLE_Y, 0])
        pic = photo("card_person", h=3.1).move_to([0, CARD_Y - 0.35, 0])
        self.play_at(41.84, FadeIn(q), FadeIn(pic), run_time=0.5)

        ans = fit(VGroup(
            label("A fan cools", 34, WHITE),
            label("PEOPLE, not ROOMS", 38, OK),
        ).arrange(DOWN, buff=0.12), SAFE_W).move_to([0, CAP_Y + 0.25, 0])
        self.play_at(43.56, FadeIn(ans, shift=UP * 0.15), run_time=0.5)
        self.clear_at(45.90, q, pic, ans, run_time=0.45)

    # ---------- beat 6: 46.45 - 70.35  boundary layer and h ----------
    def b6_boundary(self):
        head = label("The boundary layer", 32, WHITE).move_to([0, TITLE_Y, 0])
        y0 = CARD_Y - 0.35

        skin = Rectangle(width=3.5, height=0.42, color="#C98C6B", fill_opacity=1,
                         stroke_width=0).move_to([0, y0 - 0.21, 0])
        skin_lbl = label("skin", 22, "#2A1C14").move_to(skin.get_center())
        film = Rectangle(width=3.5, height=0.85, color="#2C4152", fill_opacity=0.55,
                         stroke_color=ACC, stroke_width=2)
        film.next_to(skin, UP, buff=0)
        film_lbl = label("still, humid film", 22, ACC).move_to(
            [0, film.get_center()[1], 0])

        self.play_at(46.45, FadeIn(head), FadeIn(skin), FadeIn(skin_lbl), run_time=0.5)
        self.play_at(48.20, FadeIn(film), FadeIn(film_lbl), run_time=0.5)

        qarr = VGroup(*[
            Arrow([x, y0 + 0.05, 0], [x, y0 + 1.05, 0], buff=0, color=HOT,
                  stroke_width=4, max_tip_length_to_length_ratio=0.25)
            for x in (-0.95, 0.0, 0.95)
        ])
        conv = label("heat crosses it by convection", 25).move_to([0, CAP_Y, 0])
        # the film label lives where the arrows are about to be — retire it first
        self.play_at(52.20, FadeOut(film_lbl),
                     LaggedStart(*[GrowArrow(a) for a in qarr], lag_ratio=0.15),
                     FadeIn(conv), run_time=0.7)

        eq = formula(r"\dot{Q} = h\,A\,\Delta T", 46, WHITE).move_to([0, FORM_Y, 0])
        self.play_at(54.36, Write(eq), run_time=0.6)

        only = label("only h can change", 27, ACC).move_to([0, CAP_Y, 0])
        self.play_at(58.78, swap(conv, only),
                     eq.animate.set_color_by_tex("h", ACC), run_time=0.4)

        # h readout, driven by a tracker so the number and the profile agree
        htrack = ValueTracker(5.0)
        hval = always_redraw(lambda: VGroup(
            MathTex("h =", font_size=36, color=WHITE),
            DecimalNumber(htrack.get_value(), num_decimal_places=0, font_size=44,
                          color=ACC),
            MathTex(r"\mathrm{W/m^2K}", font_size=28, color=MUTED),
        ).arrange(RIGHT, buff=0.14).move_to([0, FORM_Y, 0]))

        prof = vel_arrows(1.15, y0 + 0.42, x0=-1.60, span=1.05, n=6, umax=1.30)
        still = label("still air", 25, MUTED).move_to([0, CAP_Y, 0])
        self.play_at(60.30, FadeOut(eq), FadeOut(qarr), swap(only, still),
                     FadeIn(hval), run_time=0.5)

        # blow on it: the film thins, du/dy steepens, h climbs
        blow = label("3 m/s", 25, ACC).move_to([0, CAP_Y, 0])
        thin_film = film.copy().stretch_to_fit_height(0.34)
        thin_film.next_to(skin, UP, buff=0)
        self.play_at(62.91, swap(still, blow),
                     LaggedStart(*[GrowArrow(a) for a in prof], lag_ratio=0.10),
                     run_time=0.7)
        self.play_at(64.30, Transform(film, thin_film),
                     Transform(prof, vel_arrows(0.42, y0 + 0.42, x0=-1.60, span=1.05,
                                                n=6, umax=1.30)),
                     htrack.animate.set_value(30.0), run_time=1.6)

        six = label("6x the heat flow", 32, OK).move_to([0, CAP_Y, 0])
        self.play_at(68.76, swap(blow, six), run_time=0.4)
        self.clear_at(69.80, head, skin, skin_lbl, film, prof, hval, six, run_time=0.45)

    # ---------- beat 7: 70.35 - 83.67  evaporation ----------
    def b7_evap(self):
        head = label("Evaporation matters more", 30, WHITE).move_to([0, TITLE_Y, 0])
        pic = photo("card_skin", h=2.5).move_to([0, CARD_Y + 0.05, 0])
        self.play_at(70.35, FadeIn(head), FadeIn(pic), run_time=0.5)

        drops = VGroup(*[
            VGroup(Dot(radius=0.085, color=ACC),
                   Dot(radius=0.050, color=ACC).shift(UP * 0.22),
                   Dot(radius=0.030, color=ACC).shift(UP * 0.40))
            .move_to([x, CARD_Y - 1.30, 0]) for x in (-1.1, -0.35, 0.4, 1.15)
        ])
        self.play_at(71.90, LaggedStart(*[
            FadeIn(d, shift=UP * 0.5) for d in drops], lag_ratio=0.18), run_time=0.8)

        eq = formula(r"\dot{Q} = \dot{m}\,h_{fg}", 46, WHITE).move_to([0, FORM_Y, 0])
        self.play_at(72.84, Write(eq), run_time=0.6)

        hfg = formula(r"h_{fg} = 2.4\ \mathrm{MJ/kg}", 34, ACC).move_to([0, CAP_Y, 0])
        self.play_at(76.28, FadeIn(hfg), run_time=0.5)

        res = fit(VGroup(
            label("0.1 L/h of sweat", 27, MUTED),
            label("= 67 W removed", 34, OK),
        ).arrange(DOWN, buff=0.10), SAFE_W).move_to([0, CAP_Y - 0.05, 0])
        self.play_at(79.60, FadeOut(hfg), FadeIn(res, shift=UP * 0.15), run_time=0.5)
        self.clear_at(83.10, head, pic, drops, eq, res, run_time=0.45)

    # ---------- beat 8: 83.67 - 87.40 ----------
    def b8_close(self):
        fan, blades, axis = fan_unit(R=0.85, center=[0, CARD_Y - 0.10, 0])
        spin(blades, axis, 4.0)
        line1 = label("It heats the room.", 34, HOT).move_to([0, TITLE_Y, 0])
        line2 = fit(VGroup(
            label("It just cools", 32, WHITE),
            label("YOU faster.", 40, OK),
        ).arrange(DOWN, buff=0.10), SAFE_W).move_to([0, CAP_Y + 0.15, 0])
        self.play_at(83.67, FadeIn(fan), FadeIn(line1), run_time=0.5)
        self.play_at(84.71, FadeIn(line2, shift=UP * 0.15), run_time=0.5)


def _selfcheck():
    """The geometry bugs that shipped twice: hub off its axis, arcs off-centre.

    Run: python fan_short.py
    """
    axis_want = np.array([0.3, 1.05, 0.0])
    fan, blades, axis = fan_unit(R=0.95, center=axis_want)
    assert np.allclose(axis, axis_want), axis

    hub = fan[4]                                  # guard, grille, spokes, blades, hub
    assert np.allclose(hub.get_center(), axis_want, atol=1e-9), hub.get_center()

    # The blades are 5-fold symmetric, so their bounding box is NOT centred on
    # the axis - use the point mean, which is.
    def blade_centroid():
        return np.vstack([b.get_all_points() for b in blades]).mean(axis=0)

    def blade_radii():
        pts = np.vstack([b.get_all_points() for b in blades])
        return np.sort(np.linalg.norm(pts[:, :2] - axis_want[:2], axis=1))

    assert np.allclose(blade_centroid(), axis_want, atol=1e-9), blade_centroid()
    r_before = blade_radii()
    for _ in range(2600):                         # the full 87 s at 30 fps
        blades.rotate(-0.1, about_point=axis)
    drift = np.linalg.norm(blade_centroid() - axis_want)
    assert drift < 1e-9, f"blades drifted {drift:.2e} off the hub axis"
    # every point must keep its distance from the axis: a pure rotation, no shear
    assert np.abs(blade_radii() - r_before).max() < 1e-9, "blade shape distorted"

    # three current arcs must share the motor's centre, 120 deg apart
    c = np.array([0.0, 1.2, 0.0])
    arcs = [Arc(radius=1.12, start_angle=i * TAU / 3, angle=0.9, arc_center=c)
            for i in range(3)]
    for a in arcs:
        r = np.linalg.norm(a.get_all_points()[:, :2] - c[:2], axis=1)
        # 1e-3, not 0: Manim draws arcs as cubic Beziers whose control points sit
        # just outside the true circle. Anything larger means a real off-centre.
        assert abs(r.mean() - 1.12) < 1e-3 and r.std() < 1e-3, (r.mean(), r.std())

    # a fan with a stand: the bounding box is NOT the hub - this is the bug that bit
    whole_bbox = (fan.get_bottom() + fan.get_top()) / 2
    assert abs(whole_bbox[1] - axis_want[1]) > 0.1, "stand should skew the bbox"

    # the bearing runs two rotations about one point - the exact shape of the bug
    # that shipped twice. Both must stay concentric for the whole beat.
    bc = np.array([0.0, 1.2, 0.0])
    _brg, brg_shaft, brg_balls = bearing(center=bc)

    def ball_pts():
        return np.vstack([b.get_all_points() for b in brg_balls])

    assert np.allclose(ball_pts().mean(axis=0), bc, atol=1e-9), ball_pts().mean(axis=0)
    r_before = np.sort(np.linalg.norm(ball_pts()[:, :2] - bc[:2], axis=1))
    key_before = np.linalg.norm(brg_shaft[1].get_all_points()[:, :2] - bc[:2], axis=1).max()
    for _ in range(2600):
        brg_shaft.rotate(-0.1, about_point=bc)
        brg_balls.rotate(-0.05, about_point=bc)     # cage at half shaft speed
    drift = np.linalg.norm(ball_pts().mean(axis=0) - bc)
    assert drift < 1e-9, f"ball cage drifted {drift:.2e} off the shaft axis"
    r_after = np.sort(np.linalg.norm(ball_pts()[:, :2] - bc[:2], axis=1))
    assert np.abs(r_after - r_before).max() < 1e-9, "balls left their race"
    key_after = np.linalg.norm(brg_shaft[1].get_all_points()[:, :2] - bc[:2], axis=1).max()
    assert abs(key_after - key_before) < 1e-9, "keyway changed length"

    # Cue anchors must be non-decreasing. at() silently does nothing when the
    # clock is already past the mark, so one late fade desyncs everything after
    # it with no error anywhere - the failure this file was restructured to stop.
    # Beats are read in source order because that is also their play order;
    # construct() is skipped, its trailing at(87.40) would look like a jump back.
    import re, pathlib
    src = pathlib.Path(__file__).read_text("utf-8")
    marks = []
    for beat in re.split(r"\n    def (?=b\d_)", src)[1:]:
        marks += [float(m) for m in
                  re.findall(r"self\.(?:play_at|clear_at|at)\((\d+\.\d+)", beat)]
    bad = [(a, b) for a, b in zip(marks, marks[1:]) if b < a]
    assert not bad, f"cue anchors go backwards at {bad}"
    assert marks and marks[-1] <= 87.40, f"last anchor {marks[-1]} past the narration"

    print(f"selfcheck ok - hub on axis, blades concentric, arcs concentric, "
          f"bearing on axis, {len(marks)} cue anchors monotone")


if __name__ == "__main__":
    _selfcheck()
