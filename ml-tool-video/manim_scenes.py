"""Manim scenes for the "6 websites every engineer must know" reel (1080x1920).

Render (from this folder):
  manim -qh --fps 30 -r 1080,1920 manim_scenes.py Intro
  manim -qh --fps 30 -r 1080,1920 manim_scenes.py Outro
  SITE=1 manim -qh --fps 30 -r 1080,1920 manim_scenes.py Card
  SITE=1 manim -qh --fps 30 -r 1080,1920 -t manim_scenes.py Header   # transparent
"""
import os
from manim import *

config.frame_height = 16
config.frame_width = 9

BG = "#0b1020"
INK = "#e8ecff"
MUTE = "#8f9bc7"
FONT = "Inter"

SITES = [
    ("System Design", "designed-to-scale.vercel.app", "#7C9CFF"),
    ("Networking", "protocol-explorer-alpha.vercel.app", "#3FD2E0"),
    ("Electronics 101", "electronics-101-six.vercel.app", "#FFB547"),
    ("Learn Arduino", "learn-arduino-red.vercel.app", "#2EC4B6"),
    ("RoverKit", "roverkit.vercel.app", "#FF7A59"),
    ("Algorithms", "byte-sized-algorithms.vercel.app", "#FF4D6D"),
]


def T(s, size=40, color=INK, weight=BOLD):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight)


def badge(n, color, side=1.0, size=56):
    sq = RoundedRectangle(corner_radius=side * 0.22, width=side, height=side,
                          fill_color=color, fill_opacity=1, stroke_width=0)
    num = T(str(n), size=size, color=BG, weight=HEAVY).move_to(sq)
    return VGroup(sq, num)


def dot_grid(color="#1c2650"):
    dots = VGroup(*[Dot([x, y, 0], radius=0.025, color=color)
                    for x in np.arange(-4.5, 4.6, 0.6) for y in np.arange(-8, 8.1, 0.6)])
    return dots


class Intro(Scene):
    def construct(self):
        self.camera.background_color = BG
        grid = dot_grid()
        self.add(grid)
        glow = Circle(radius=4, fill_color="#2a3a8a", fill_opacity=0.35, stroke_width=0).shift(UP * 2.2)
        self.play(FadeIn(glow, scale=0.5), run_time=0.4)

        six = T("6", size=420, weight=HEAVY).shift(UP * 3.3)
        six.set_color_by_gradient("#3FD2E0", "#7C9CFF", "#FF4D6D")
        title = T("WEBSITES", size=120, weight=HEAVY).next_to(six, DOWN, buff=0.15)
        title.scale_to_fit_width(8.0)
        sub = T("every engineer must know", size=52, color="#3FD2E0", weight=SEMIBOLD)
        sub.scale_to_fit_width(7.4).next_to(title, DOWN, buff=0.35)

        self.play(SpinInFromNothing(six), run_time=0.6)
        self.play(Write(title), run_time=0.5)
        self.play(FadeIn(sub, shift=UP * 0.3), run_time=0.35)

        tiles = VGroup()
        for i, (name, _, c) in enumerate(SITES):
            b = badge(i + 1, c, side=1.25, size=64)
            lab = T(["System Design","Networking","Electronics","Arduino","RoverKit","Algorithms"][i], size=26, color=MUTE, weight=SEMIBOLD)
            lab.next_to(b, DOWN, buff=0.15)
            tiles.add(VGroup(b, lab))
        tiles.arrange_in_grid(rows=2, cols=3, buff=(0.75, 0.5)).shift(DOWN * 4.2)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 1.2, scale=0.6) for t in tiles], lag_ratio=0.12), run_time=1.1)
        self.play(*[Indicate(t[0], scale_factor=1.12, color=None) for t in tiles], run_time=0.5)
        self.wait(0.55)


class Card(Scene):
    """Title card shown before a site's recording (about 1.5 s)."""
    def construct(self):
        i = int(os.environ.get("SITE", "1"))
        name, url, c = SITES[i - 1]
        self.camera.background_color = BG
        self.add(dot_grid())
        blob = Circle(radius=0.1, fill_color=c, fill_opacity=1, stroke_width=0)
        self.play(blob.animate.scale(110), run_time=0.45, rate_func=rush_into)
        num = T(f"0{i}", size=300, color=BG, weight=HEAVY).shift(UP * 1.6)
        nm = T(name, size=96, color=BG, weight=HEAVY).next_to(num, DOWN, buff=0.2)
        if nm.width > 8.2:
            nm.scale_to_fit_width(8.2)
        pill = RoundedRectangle(corner_radius=0.3, width=min(8.4, len(url) * 0.2 + 0.8), height=0.62,
                                fill_color=BG, fill_opacity=0.9, stroke_width=0)
        u = T(url, size=34, color=c, weight=SEMIBOLD)
        if u.width > pill.width - 0.4:
            u.scale_to_fit_width(pill.width - 0.4)
        pill.next_to(nm, DOWN, buff=0.45)
        u.move_to(pill)
        self.play(FadeIn(num, shift=DOWN * 0.8, scale=1.4), run_time=0.3)
        self.play(Write(nm), FadeIn(pill), run_time=0.35)
        self.play(AddTextLetterByLetter(u), run_time=0.3)
        self.wait(0.1)


class Header(Scene):
    """Transparent header bar overlaid on the recording (rendered with -t)."""
    def construct(self):
        i = int(os.environ.get("SITE", "1"))
        name, url, c = SITES[i - 1]
        top = config.frame_height / 2
        bar = Rectangle(width=9.2, height=2.05, fill_color=BG, fill_opacity=0.93, stroke_width=0)
        bar.move_to([0, top - 1.025, 0])
        b = badge(i, c, side=1.0, size=60).move_to([-3.6, top - 0.85, 0])
        nm = T(name.upper(), size=54, weight=HEAVY)
        if nm.width > 6.4:
            nm.scale_to_fit_width(6.4)
        nm.next_to(b, RIGHT, buff=0.3).align_to(b, UP).shift(DOWN * 0.02)
        u = T(url, size=28, color=c, weight=SEMIBOLD).next_to(nm, DOWN, buff=0.12, aligned_edge=LEFT)
        segs = VGroup()
        for k in range(6):
            col = c if k < i else "#2a3566"
            segs.add(RoundedRectangle(corner_radius=0.05, width=1.33, height=0.12, fill_color=col,
                                      fill_opacity=1 if k < i - 1 else (1 if k == i - 1 else 0.9), stroke_width=0))
        segs.arrange(RIGHT, buff=0.08).move_to([0, top - 1.85, 0])
        live = VGroup(Dot(radius=0.09, color="#FF4D6D"), T("LIVE DEMO", size=22, color=MUTE, weight=BOLD)).arrange(RIGHT, buff=0.12)
        live.move_to([3.45, top - 0.55, 0])
        grp = VGroup(bar, b, nm, u, segs)
        grp.shift(UP * 2.3)
        self.add(grp)
        self.play(grp.animate.shift(DOWN * 2.3), run_time=0.45, rate_func=smooth)
        self.play(Indicate(b, scale_factor=1.15, color=None), run_time=0.4)
        self.wait(0.15)


class Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(dot_grid())
        head = T("Save these 6", size=104, weight=HEAVY).scale_to_fit_width(7.6).shift(UP * 5.6)
        head.set_color_by_gradient("#3FD2E0", "#7C9CFF", "#FF4D6D")
        self.play(Write(head), run_time=0.6)
        rows = VGroup()
        for i, (name, _, c) in enumerate(SITES):
            b = badge(i + 1, c, side=0.9, size=46)
            t = T(name, size=56).next_to(b, RIGHT, buff=0.35)
            chk = VMobject(stroke_color="#3ddc97", stroke_width=10).set_points_as_corners(
                [[-0.25, 0, 0], [-0.05, -0.22, 0], [0.32, 0.25, 0]])
            rows.add(VGroup(b, t, chk))
        rows.arrange(DOWN, buff=0.42, aligned_edge=LEFT).shift(UP * 0.4 + LEFT * 0.6)
        for r in rows:
            r[2].move_to([3.5, r[0].get_y(), 0])
        self.play(LaggedStart(*[FadeIn(VGroup(r[0], r[1]), shift=RIGHT * 0.8) for r in rows], lag_ratio=0.15), run_time=1.3)
        self.play(LaggedStart(*[Create(r[2]) for r in rows], lag_ratio=0.12), run_time=0.9)
        btn = RoundedRectangle(corner_radius=0.45, width=6.4, height=1.25, fill_color="#FF4D6D", fill_opacity=1, stroke_width=0)
        btn.set_color_by_gradient("#FF4D6D", "#7C9CFF")
        lab = T("Follow for more", size=60, weight=HEAVY).move_to(btn)
        cta = VGroup(btn, lab).shift(DOWN * 5.4)
        self.play(GrowFromCenter(cta), run_time=0.5)
        self.play(Indicate(cta, scale_factor=1.08, color=None), run_time=0.6)
        self.play(Indicate(cta, scale_factor=1.08, color=None), run_time=0.6)
        self.wait(float(os.environ.get("OUTRO_HOLD", "1.6")))
