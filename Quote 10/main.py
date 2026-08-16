from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1920
config.pixel_height = 1080



class Quote_10(Scene):
    def construct(self):
        Manim_Logo = ManimBanner(dark_theme = True).scale(0.8)
        self.play(Create(Manim_Logo),run_time=4)
        self.wait()
        self.play(FadeOut(Manim_Logo))
        Quote = Tex(
            r"\begin{flushleft}"
            r"\text{Mathematics,}\\"
            r"\text{in general, } \\"
            r"\text{is fundamentally}\\"
            r"\text{the science of } \\"
            r"\text{self-evident things.} \\"
            r"\text{\textit{- Felix Klein}}"
            r"\end{flushleft}",stroke_color = WHITE).scale(0.92).set_color("#F59E0B").shift(LEFT*1.7+UP*0.4)
        Felix_Klein = ImageMobject("Felix_Christian_Klein.jpg").scale(1).shift(RIGHT*2.7)
        Felix_Klein.set_width(2.5)
        self.play(FadeIn(Felix_Klein),run_time=2.5,rate_func=smooth)
        
        self.play(Write(Quote),run_time = 5)
        self.play(Circumscribe(Quote, shape=Rectangle, color=WHITE,fade_out=True,time_width=1.5,buff=0.3,),run_time=1.5)
        self.wait()
        self.play(FadeOut(*self.mobjects))


class Thumbhnail(Scene):
    def construct(self):
        Felix_Klein = ImageMobject("Felix_Christian_Klein.jpg").scale(1).shift(RIGHT*2.7)
        Felix_Klein.set_width(2.5)
        self.add(Felix_Klein)
        Title = Tex(r"$\mathbb{M}$athematician's $\mathbb{Q}$uotes").to_edge(LEFT).shift(LEFT*0.3+UP*0.5).set_color("#F59E0B")
        Mathematician = Tex(r"\textit{- Felix Klein}").next_to(Title, DOWN,aligned_edge=RIGHT,buff=0.1).scale(0.7).shift(RIGHT*0.5)
        self.add(Title)
        self.add(Mathematician)


