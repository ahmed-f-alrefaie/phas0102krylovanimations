from manim import *

import numpy as np


class Span(Scene):

    def construct(self):
        
        plane = NumberPlane()
        plane.add_coordinates()


        vec_1 = Vector(np.array([1.5,1.2]), color=RED)
        vec_2 = Vector(np.array([-0.5, -1.3]), color=GREEN)

        vec_1.z_index = 1
        vec_2.z_index = 1

        basis_x_label = MathTex(r"\hat{v_0}").add_background_rectangle().next_to(vec_1.get_end(), RIGHT)
        basis_y_label = MathTex(r"\hat{v_1}").add_background_rectangle().next_to(vec_2.get_end(), DOWN)
        self.play(DrawBorderThenFill(plane))
        self.wait()
        self.play(GrowArrow(vec_1), GrowArrow(vec_2))
        self.play(Write(basis_x_label), Write(basis_y_label))

        self.wait(1)

        n_vectors = 100
        vectors = []
        for i in range(n_vectors):
            a = np.random.uniform(-10,10)
            b = np.random.uniform(-10,10)
            vec = a*vec_1.get_end() + b*vec_2.get_end()
            new_vector = Vector(vec, color=YELLOW).set_opacity(0.3)
            vectors.append(new_vector)

        self.play(*[GrowArrow(v) for v in vectors], run_time=2)
        self.wait(2)

        math_tex = MathTex(r"\text{span}\{\hat{v_0}, \hat{v_1}\}").add_background_rectangle()
        math_tex.z_index = 2
        self.play(Write(math_tex))



        # # Create ghost vectors for basis vectors
        # ghost_i = Vector(np.array([2,0]), color=RED).set_opacity(0.6)
        # # Ghost vector for j, origin at end of ghost_i
        # ghost_j = Vector(np.array([0,3]), color=GREEN).set_opacity(0.6).shift(ghost_i.get_end())
        
        # self.play(GrowArrow(ghost_i))
        # self.play(GrowArrow(ghost_j))


        # v_vector_text = MathTex(r"\vec{v} = \begin{bmatrix} 2 \\ 3 \end{bmatrix} = 2\hat{i} + 3\hat{j} ").add_background_rectangle().to_corner(DL)

        # self.play(Write(v_vector_text))


