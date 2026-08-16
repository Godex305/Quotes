from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080



class Quota_5_Image(ThreeDScene):
    def construct(self):
        Quote = VGroup(
                    Tex(r"\text{Every body of"),
                    Tex(r"\text{discovery is}"),
                    Tex(r"\text{mathematical in form}"),
                    Tex(r"\text{because there is }"),
                    Tex(r"\text{no other guidence }"),
                    Tex(r"\text{we can have.}"),
                    Tex(r"\text{\textit{- Charles Darwin}}")).scale(1).set_color("#DE2040").to_edge(LEFT).shift(UP).arrange(DOWN,aligned_edge=LEFT,buff=0.12).to_edge(LEFT)
        Charles_Darwin = SVGMobject("Charles Darwin.svg").scale(1.8).shift(RIGHT*2.7).set_stroke(WHITE,0.5)
        bg_1 = SVGMobject("Post_bg_svg_2.svg").scale(6).set_opacity(0.2).set_stroke(WHITE,1).set_fill(BLACK)
        self.add(bg_1, Quote, Charles_Darwin)