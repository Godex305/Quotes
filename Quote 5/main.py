from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1920
config.pixel_height = 1080



class Quote_5(Scene):
    def construct(self):
        Manim_Logo = ManimBanner(dark_theme = True).scale(0.8)
        self.play(Create(Manim_Logo),run_time=4)
        self.wait()
        self.play(FadeOut(Manim_Logo))
        Quote = VGroup(
            Tex(r"\text{Every body of discovery}"),
            Tex(r"\text{is mathematical in form}"),
            Tex(r"\text{because there is no other}"),
            Tex(r"\text{guidence we can have.}"),
            Tex(r"\text{\textit{- Charles Darwin}}")).scale(0.86).set_color("#DE2040").arrange(DOWN,aligned_edge=LEFT,buff=0.12).to_edge(LEFT)
        Charles_Darwin = SVGMobject("Charles Darwin.svg").scale(1.5).shift(RIGHT*2.7).set_stroke(WHITE,0.5)
        self.play(DrawBorderThenFill(Charles_Darwin),run_time=5,rate_func=smooth)
        self.play(Write(Quote),run_time = 5)
        self.play(Circumscribe(Quote, shape=Rectangle, color=WHITE,fade_out=True,time_width=1.5,buff=0.3,),run_time=1.5)
        self.wait()
        self.play(FadeOut(*self.mobjects))


class Thumbnail(Scene):
    def construct(self):
        Charles_Darwin = SVGMobject("Charles Darwin.svg").scale(1.5).shift(RIGHT*2.7).set_stroke(WHITE,0.5)
        self.add(Charles_Darwin)
        Title = Tex(r"$\mathbb{M}$athematician's $\mathbb{Q}$uotes").to_edge(LEFT).shift(UP*0.5+LEFT*0.3).set_color("#DE2040")
        Mathematician = Tex(r"\textit{- Charles Darwin}").next_to(Title, DOWN,aligned_edge=RIGHT,buff=0.1).scale(0.7).shift(RIGHT*0.5)
        self.add(Title)
        self.add(Mathematician)
