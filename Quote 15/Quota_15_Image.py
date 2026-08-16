from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080


class Quote_15_Image(ThreeDScene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                        r"\text{He Who seeks} \\"
                        r"\text{for methods without} \\"
                        r"\text{having a definite} \\"
                        r"\text{problem in mind seeks } \\"
                        r"\text{for the most} \\"
                        r"\text{part in vein.} \\"
                        r"\text{\textit{- David Hilbert}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(0.87).set_color("#A78BFA").to_edge(LEFT)
        Hilbert= ImageMobject("David_hilbert.jpg").scale(3).shift(RIGHT*2.5)
        Hilbert.set_width(3)
        bg_1 = SVGMobject("Post_bg_svg_2.svg").scale(5).set_opacity(0.2).set_stroke(WHITE,0.5).set_fill(BLACK).shift(DOWN*0.5)
        Hilbert.set_z_index(2)
        bg_1.set_z_index(1)
        self.add(Quote,Hilbert,bg_1)