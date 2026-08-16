from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080



class Quota_1_Image(ThreeDScene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                    r"\text{Mathematics is}\\"
                    r"\text{the indispensable}\\"
                    r"\text{instrument of}\\"
                    r"\text{all physical research.} \\"
                    r"\text{\textit{- Immanuel Kant}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(1).set_color("#549FDD").to_edge(LEFT).shift(UP)
        Immanuel_Kant = SVGMobject("quote 1.svg").scale(3).shift(RIGHT*2).set_stroke(WHITE,0.5).set_fill(BLACK)
        bg_1 = SVGMobject("Post_bg_svg_1.svg").scale(6).set_opacity(0.2).set_stroke(WHITE,0.5).set_fill(BLACK).shift(DOWN)
        self.add(bg_1, Quote, Immanuel_Kant)