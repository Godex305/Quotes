from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080



class Quota_3_Image(ThreeDScene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                    r"\text{Mathematics is}\\"
                    r"\text{the Queen of Sciences}\\"
                    r"\text{and Arithmetic is}\\"
                    r"\text{the Queen of} \\"
                    r"\text{Mathematics} \\"
                    r"\text{\textit{- Carl Friedrich Gauss}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(0.8).set_color("#825BDC").to_edge(LEFT)
        Gauss = ImageMobject("gauss.jpg").scale(3).shift(RIGHT*2)
        Gauss.set_width(3)
        bg_1 = SVGMobject("Post_bg_svg_1.svg").scale(6).set_opacity(0.2).set_stroke(WHITE,1).set_fill(BLACK)
        self.add(bg_1, Quote, Gauss)