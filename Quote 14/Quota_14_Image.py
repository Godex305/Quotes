from manim import *
import numpy as np

config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1080


class Quote_14_Image(ThreeDScene):
    def construct(self):
        Quote = Tex(
                    r"\begin{flushleft}"
                                r"\text{One should study} \\"
                                            r"\text{Mathematics because} \\"
                                            r"\text{it is only through} \\"
                                            r"\text{Mathematics that nature } \\"
                                            r"\text{can be conceived in } \\"
                                            r"\text{ harmonious form.} \\"
                                            r"\text{\textit{- George David Birkhoff}}"
                    r"\end{flushleft}",stroke_color = WHITE).scale(0.87).set_color("#34D399").to_edge(LEFT)
        Birkhoff= ImageMobject("George_David_Birkhoff.jpg").scale(3).shift(RIGHT*2.5)
        Birkhoff.set_width(3)
        bg_1 = SVGMobject("Post_bg_svg_1.svg").scale(5).set_opacity(0.2).set_stroke(WHITE,0.5).set_fill(BLACK).shift(DOWN*0.5)
        Birkhoff.set_z_index(2)
        bg_1.set_z_index(1)
        self.add(Quote,Birkhoff,bg_1)