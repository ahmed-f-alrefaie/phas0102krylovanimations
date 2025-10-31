from manim import *

import numpy as np


class Basis(Scene):

    def construct(self):
        
        plane = NumberPlane()
        plane.add_coordinates()


        basis_x = Vector(np.array([1,0]), color=RED)
        basis_y = Vector(np.array([0,1]), color=GREEN)
        vector = Vector(np.array([2,3]), color=YELLOW)
        vector_label = MathTex(r"(2,3)").add_background_rectangle().next_to(vector.get_end(), RIGHT)
        basis_x_label = MathTex(r"\hat{i}").add_background_rectangle().next_to(basis_x.get_end(), RIGHT)
        basis_y_label = MathTex(r"\hat{j}").add_background_rectangle().next_to(basis_y.get_end(), UP)
        self.play(DrawBorderThenFill(plane))
        self.wait()
        self.play(GrowArrow(vector), Write(vector_label))
        self.wait() 
        self.play(GrowArrow(basis_x), GrowArrow(basis_y))
        self.play(Write(basis_x_label), Write(basis_y_label))

        self.wait(2)

        i_hat_text = MathTex(r"COOL \hat{i} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}").add_background_rectangle()
        j_hat_text = MathTex(r"\hat{j} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}").add_background_rectangle()

        ij_group = VGroup(i_hat_text, j_hat_text).arrange(DOWN, aligned_edge=LEFT).to_corner(UL)


        self.play(Write(ij_group))



        # Create ghost vectors for basis vectors
        ghost_i = Vector(np.array([2,0]), color=RED).set_opacity(0.6)
        # Ghost vector for j, origin at end of ghost_i
        ghost_j = Vector(np.array([0,3]), color=GREEN).set_opacity(0.6).shift(ghost_i.get_end())
        
        self.play(GrowArrow(ghost_i))
        self.play(GrowArrow(ghost_j))


        v_vector_text = MathTex(r"\vec{v} = \begin{bmatrix} 2 \\ 3 \end{bmatrix} = 2\hat{i} + 3\hat{j} ").add_background_rectangle().to_corner(DL)

        self.play(Write(v_vector_text))


