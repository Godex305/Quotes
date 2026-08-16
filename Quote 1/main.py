from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1920
config.pixel_height = 1080



class Quote_1(Scene):
    def construct(self):
        Manim_Logo = ManimBanner(dark_theme = True).scale(0.8)
        self.play(Create(Manim_Logo),run_time=4)
        self.wait()
        self.play(FadeOut(Manim_Logo))
        Quote = Tex(
            r"\begin{flushleft}"
            r"\text{Mathematics is}\\"
            r"\text{the indispensable}\\"
            r"\text{instrument of}\\"
            r"\text{all physical research.} \\"
            r"\text{\textit{- Immanuel Kant}}"
            r"\end{flushleft}",stroke_color = WHITE).scale(1).set_color("#549FDD").shift(LEFT*1.7+UP*0.4)
        Immanuel_Kant = SVGMobject("quote 1.svg").scale(2).shift(RIGHT*2.7).set_stroke(WHITE,0.5).set_fill(BLACK)
        self.play(DrawBorderThenFill(Immanuel_Kant),run_time=5,rate_func=smooth)
        self.play(Write(Quote),run_time = 5)
        self.play(Circumscribe(Quote, shape=Rectangle, color=WHITE,fade_out=True,time_width=1.5,buff=0.3,),run_time=1.5)
        self.wait()
        self.play(FadeOut(*self.mobjects))


class Thumbhnail(Scene):
    def construct(self):
        Immanuel_Kant = SVGMobject("quote 1.svg").scale(2).shift(RIGHT*2.7).set_stroke(WHITE,0.5).set_fill(BLACK)
        self.add(Immanuel_Kant)
        Title = Tex(r"$\mathbb{M}$athematician's $\mathbb{Q}$uotes").to_edge(LEFT).shift(UP+LEFT*0.3).set_color("#549FDD")
        Mathematician = Tex(r"\textit{- Immanuel Kant}").next_to(Title, DOWN,aligned_edge=RIGHT,buff=0.1).scale(0.7).shift(RIGHT*0.5)
        self.add(Title)
        self.add(Mathematician)
