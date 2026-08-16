from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1920
config.pixel_height = 1080



class Quote_9(Scene):
    def construct(self):
        Manim_Logo = ManimBanner(dark_theme = True).scale(0.8)
        self.play(Create(Manim_Logo),run_time=4)
        self.wait()
        self.play(FadeOut(Manim_Logo))
        Quote = Tex(
            r"\begin{flushleft}"
            r"\text{With the calculus as}\\"
            r"\text{a key, Mathematics can} \\"
            r"\text{be succesfully applied}\\"
            r"\text{to the explanation} \\"
            r"\text{of the course of Nature} \\"
            r"\text{\textit{- A. N. Whitehead}}"
            r"\end{flushleft}",stroke_color = WHITE).scale(0.92).set_color("#FBBF24").shift(LEFT*1.7+UP*0.4)
        A_N_Whitehead = ImageMobject("ANWhitehead.jpg").scale(1).shift(RIGHT*2.7)
        A_N_Whitehead.set_width(2.5)
        self.play(FadeIn(A_N_Whitehead),run_time=2.5,rate_func=smooth)
        
        self.play(Write(Quote),run_time = 5)
        self.play(Circumscribe(Quote, shape=Rectangle, color=WHITE,fade_out=True,time_width=1.5,buff=0.3,),run_time=1.5)
        self.wait()
        self.play(FadeOut(*self.mobjects))


class Thumbhnail(Scene):
    def construct(self):
        A_N_Whitehead = ImageMobject("Whitehead.jpg").scale(1).shift(RIGHT*2.7)
        A_N_Whitehead.set_width(2.5)
        self.add(A_N_Whitehead)
        Title = Tex(r"$\mathbb{M}$athematician's $\mathbb{Q}$uotes").to_edge(LEFT).shift(LEFT*0.3+UP*0.5).set_color("#FBBF24")
        Mathematician = Tex(r"\textit{- A. N. Whitehead}").next_to(Title, DOWN,aligned_edge=RIGHT,buff=0.1).scale(0.7).shift(RIGHT*0.5)
        self.add(Title)
        self.add(Mathematician)


