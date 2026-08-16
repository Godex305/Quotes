from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080



class Quota_4_Image(ThreeDScene):
    def construct(self):
        Quote = VGroup(
                    Tex(r"\text{Mathematics is}"),
                    Tex(r"\text{the art of }"),
                    Tex(r"\text{saying many things"),
                    Tex(r"\text{in many different ways.}"),
                    Tex(r"\text{\textit{- Bertrand Russell}}")).scale(1).set_color("#AF25BE").to_edge(LEFT).shift(UP).arrange(DOWN,aligned_edge=LEFT,buff=0.12).to_edge(LEFT)
        Bertrand_Russell = SVGMobject("Bertrand_Russell.svg").scale(1.5).shift(RIGHT*2.7).set_stroke(WHITE,0.5).set_fill(BLACK)
        bg_1 = SVGMobject("Post_bg_svg_1.svg").scale(6).set_opacity(0.2).set_stroke(WHITE,1).set_fill(BLACK)
        self.add(bg_1, Quote, Bertrand_Russell)