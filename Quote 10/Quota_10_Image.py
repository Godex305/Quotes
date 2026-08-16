from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080



class Quota_10_Image(ThreeDScene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                                r"\text{Mathematics,}\\"
                                r"\text{in general, } \\"
                                r"\text{is fundamentally}\\"
                                r"\text{the science of } \\"
                                r"\text{self-evident things.} \\"
                                r"\text{\textit{- Felix Klein}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(0.92).set_color("#F59E0B").to_edge(LEFT)
        Felix_Klein= ImageMobject("Felix_Christian_Klein.jpg").scale(3).shift(RIGHT*2.5)
        Felix_Klein.set_width(3)
        bg_1 = SVGMobject("Post_bg_svg_1.svg").scale(5).set_opacity(0.2).set_stroke(WHITE,0.5).set_fill(BLACK).shift(DOWN*0.5)
        Felix_Klein.set_z_index(2)
        bg_1.set_z_index(1)
        self.add(Quote,Felix_Klein,bg_1)