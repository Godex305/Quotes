from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080


class Quote_16_Image(ThreeDScene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                        r"\text{The moving power} \\"
                                    r"\text{of mathematical} \\"
                                    r"\text{invention is not} \\"
                                    r"\text{reasoning but} \\"
                                    r"\text{imagination.} \\"
                                    r"\text{\textit{- Augustus De Morgan}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(0.87).set_color("#FB923C").to_edge(LEFT)
        DeMorgan= ImageMobject("DMorgan.jpg").scale(3).shift(RIGHT*2.5)
        DeMorgan.set_width(3)
        bg_1 = SVGMobject("Post_bg_svg_2.svg").scale(5).set_opacity(0.2).set_stroke(WHITE,0.5).set_fill(BLACK).shift(DOWN*0.5)
        DeMorgan.set_z_index(2)
        bg_1.set_z_index(1)
        self.add(Quote,DeMorgan,bg_1)