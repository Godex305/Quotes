from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080



class Quota_9_Image(ThreeDScene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                                r"\text{With the calculus as}\\"
                                r"\text{a key, Mathematics can} \\"
                                r"\text{be succesfully applied}\\"
                                r"\text{to the explanation} \\"
                                r"\text{of the course of Nature} \\"
                                r"\text{\textit{- A. N. Whitehead}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(0.92).set_color("#FBBF24").to_edge(LEFT)
        A_N_Whitehead= ImageMobject("ANWhitehead.jpg").scale(3).shift(RIGHT*2.5)
        A_N_Whitehead.set_width(3)
        bg_1 = SVGMobject("Post_bg_svg_2.svg").scale(5).set_opacity(0.2).set_stroke(WHITE,0.5).set_fill(BLACK).shift(DOWN*0.5)
        A_N_Whitehead.set_z_index(2)
        bg_1.set_z_index(1)
        self.add(Quote,A_N_Whitehead,bg_1)