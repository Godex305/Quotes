from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080



class Quota_2_Image(ThreeDScene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                    r"\text{A mathematician}\\"
                    r"\text{knows how to}\\"
                    r"\text{solve a problem,}\\"
                    r"\text{he can not solve it.} \\"
                    r"\text{\textit{- W. E. Milne}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(1).set_color("#825BDC").to_edge(LEFT)
        W_E_Milne = ImageMobject("W. E. Milne.png").scale(3).shift(RIGHT*2)
        W_E_Milne.set_width(3)
        bg_1 = SVGMobject("Post_bg_svg_2.svg").scale(6).set_opacity(0.2).set_stroke(WHITE,0.5).set_fill(BLACK).shift(DOWN)
        W_E_Milne.set_z_index(2)
        bg_1.set_z_index(1)
        self.add(Quote,W_E_Milne,bg_1)