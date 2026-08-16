from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080



class Quota_8_Image(ThreeDScene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                    r"\text{Mathematics}\\"
                    r"\text{is both the} \\"
                    r"\text{queen and the}\\"
                    r"\text{hand-maiden of} \\"
                    r"\text{all sciences.} \\"
                    r"\text{\textit{- E. T. Bell}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(1).set_color("#34D399").to_edge(LEFT)
        E_T_Bell= ImageMobject("Bell.jpg").scale(3).shift(RIGHT*2)
        E_T_Bell.set_width(3)
        bg_1 = SVGMobject("Post_bg_svg_1.svg").scale(5).set_opacity(0.2).set_stroke(WHITE,0.5).set_fill(BLACK).shift(DOWN*0.5)
        E_T_Bell.set_z_index(2)
        bg_1.set_z_index(1)
        self.add(Quote,E_T_Bell,bg_1)