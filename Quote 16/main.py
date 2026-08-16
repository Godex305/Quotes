from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1920
config.pixel_height = 1080



class Quote_16(Scene):
    def construct(self):
        Manim_Logo = ManimBanner(dark_theme = True).scale(0.8)
        self.play(Create(Manim_Logo),run_time=4)
        self.wait()
        self.play(FadeOut(Manim_Logo))
        Quote = Tex(
            r"\begin{flushleft}"
            r"\text{The moving power} \\"
            r"\text{of mathematical} \\"
            r"\text{invention is not} \\"
            r"\text{reasoning but} \\"
            r"\text{imagination.} \\"
            r"\text{\textit{- Augustus De Morgan}}"
            r"\end{flushleft}",stroke_color = WHITE).scale(0.95).set_color("#FB923C").shift(LEFT*1.7+UP*0.4)
        DeMorgan = ImageMobject("DMorgan.jpg").scale(1).shift(RIGHT*2.7)
        DeMorgan.set_width(2.7)
        self.play(FadeIn(DeMorgan),run_time=2.5,rate_func=smooth)
        
        self.play(Write(Quote),run_time = 5)
        self.play(Circumscribe(Quote, shape=Rectangle, color=WHITE,fade_out=True,time_width=1.5,buff=0.3,),run_time=1.5)
        self.wait()
        self.play(FadeOut(*self.mobjects))


class Thumbhnail(Scene):
    def construct(self):
        DeMorgan = ImageMobject("DMorgan.jpg").scale(1).shift(RIGHT*2.7)
        DeMorgan.set_width(2.8)
        self.add(DeMorgan)
        Title = Tex(r"$\mathbb{M}$athematician's $\mathbb{Q}$uotes").to_edge(LEFT).shift(LEFT*0.3+UP*0.5).set_color("#FB923C")
        Mathematician = Tex(r"\textit{- Augustus De Morgan}").next_to(Title, DOWN,aligned_edge=RIGHT,buff=0.1).scale(0.7).shift(RIGHT*0.5)
        self.add(Title)
        self.add(Mathematician)


