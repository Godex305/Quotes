from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080


class Quote_12_Image(ThreeDScene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                                r"\text{All Mathematical}\\"
                                r"\text{truths are} \\"
                                r"\text{relative} \\"
                                r"\text{and conditional} \\"
                                r"\text{\textit{- C. P. Steinmetz}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(1.1).set_color("#F472B6").to_edge(LEFT)
        Steinmetz= ImageMobject("charls.jpg").scale(3).shift(RIGHT*2.5)
        Steinmetz.set_width(3)
        bg_1 = SVGMobject("Post_bg_svg_2.svg").scale(5).set_opacity(0.2).set_stroke(WHITE,0.5).set_fill(BLACK).shift(DOWN*0.5)
        Steinmetz.set_z_index(2)
        bg_1.set_z_index(1)
        self.add(Quote,Steinmetz,bg_1)