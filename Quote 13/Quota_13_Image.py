from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080



class Quote_13_Image(Scene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                    r"\text{The whole of}\\"
                    r"\text{science is nothing} \\"
                    r"\text{more than a}\\"
                    r"\text{refinement of } \\"
                    r"\text{everyday thinking.} \\"
                    r"\text{\textit{- Albert Einstein}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(1).set_color("#22D3EE").to_edge(LEFT)
        Albert_Einstein = SVGMobject("Einstein.svg").scale(1.5).shift(RIGHT*2.7)
        bg_1 = SVGMobject("Post_bg_svg_2.svg").scale(6).set_opacity(0.2).shift(DOWN).set_stroke(WHITE,0.5).set_fill(BLACK)
        self.add(bg_1, Quote, Albert_Einstein)