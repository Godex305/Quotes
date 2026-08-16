from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1920
config.pixel_height = 1080



class Quote_13(Scene):
    def construct(self):
        Manim_Logo = ManimBanner(dark_theme = True).scale(0.8)
        self.play(Create(Manim_Logo),run_time=4)
        self.wait()
        self.play(FadeOut(Manim_Logo))
        Quote = Tex(
            r"\begin{flushleft}"
            r"\text{The whole of}\\"
            r"\text{science is nothing} \\"
            r"\text{more than a}\\"
            r"\text{refinement of } \\"
            r"\text{everyday thinking.} \\"
            r"\text{\textit{- Albert Einstein}}"
            r"\end{flushleft}",stroke_color = WHITE).scale(1).set_color("#22D3EE").shift(LEFT*1.7+UP*0.4)
        Albert_Einstein = SVGMobject("Einstein.svg").scale(1.5).shift(RIGHT*2.7)
        self.play(FadeIn(Albert_Einstein),run_time=5,rate_func=smooth)
        self.play(Write(Quote),run_time = 5)
        self.play(Circumscribe(Quote, shape=Rectangle, color=WHITE,fade_out=True,time_width=1.5,buff=0.3,),run_time=1.5)
        self.wait()
        self.play(FadeOut(*self.mobjects))


class Thumbhnail(Scene):
    def construct(self):
        Albert_Einstein = SVGMobject("Einstein.svg").scale(2).shift(RIGHT*2.7)
        self.add(Albert_Einstein)
        Title = Tex(r"$\mathbb{M}$athematician's $\mathbb{Q}$uotes").to_edge(LEFT).shift(UP*0.4+LEFT*0.3).set_color("#22D3EE")
        Mathematician = Tex(r"\textit{- Albert Einstein}").next_to(Title, DOWN,aligned_edge=RIGHT,buff=0.1).scale(0.7).shift(RIGHT*0.5)
        self.add(Title)
        self.add(Mathematician)
