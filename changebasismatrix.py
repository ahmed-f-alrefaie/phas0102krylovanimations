from manim import *

import numpy as np


class ChangeOfBasisMatrix(Scene):

    def construct(self):
        
        # Number line
        sheer_matrix= np.array([[1,1.3],[0.1,1]])
        # create a number plane
        plane = NumberPlane()
        basis_i = Vector(np.array([1, 0]), color=RED)
        basis_j = Vector(np.array([0, 1]), color=GREEN)

        v1_basis = np.array([1, 1])/np.sqrt(2)
        v1_basis_3d = np.array([1, 1, 0])/np.sqrt(2)

        basis_x_label = MathTex(r"\hat{i}").add_background_rectangle().next_to(basis_i.get_end(), RIGHT)
        basis_y_label = MathTex(r"\hat{j}").add_background_rectangle().next_to(basis_j.get_end(), UP)


        v1_basis_vector = Vector(v1_basis, color=BLUE)
        v1_basis_vector.z_index = 10
        basis_e_label = MathTex(r"\hat{e}_1").add_background_rectangle().next_to(v1_basis_vector.get_end(), UP)

        span_line = Line(start=-10*v1_basis_3d, end=10*v1_basis_3d, color=YELLOW)

        vector_new = Vector(v1_basis*3, color=PURPLE)
        vector_new.z_index = 4

        self.add(
            plane,
            basis_i,
            basis_j,
            basis_x_label,
            basis_y_label,
            v1_basis_vector,
            basis_e_label,
            span_line,
            vector_new,

        )

        self.wait(2)

        inverse_sheer = np.linalg.inv(sheer_matrix)

        self.play(
            ApplyMatrix(sheer_matrix, vector_new),
            ApplyMatrix(sheer_matrix, plane),
        )

        self.wait(2)

        self.play(
            ApplyMatrix(inverse_sheer, vector_new),
            ApplyMatrix(inverse_sheer, plane),
        )

        qn_text = MathTex(r"Q_n = [\hat{e}_1 \ \hat{e}_2 \ ... \ \hat{e}_n]").scale(0.75).add_background_rectangle().to_corner(UL)
        e1_basis_text = MathTex(r"Q_n = \hat{e}_1 =  \begin{bmatrix} \frac{1}{\sqrt{2}} \\ \frac{1}{\sqrt{2}} \end{bmatrix}").scale(0.75).add_background_rectangle().next_to(qn_text, DOWN, aligned_edge=LEFT)
        v2_e_basis_calc = MathTex(r"Q^{-1} = [\frac{1}{\sqrt{2}} \frac{1}{\sqrt{2}}]").scale(0.75).add_background_rectangle().next_to(e1_basis_text, DOWN, aligned_edge=LEFT)
        matrix_tex = MathTex(r"A = \begin{bmatrix} 1 & 1.3 \\ 0.1 & 1 \end{bmatrix}").scale(0.75).to_corner(UL).add_background_rectangle().next_to(v2_e_basis_calc, DOWN, aligned_edge=LEFT)

        self.play(Write(qn_text), Write(e1_basis_text), Write(v2_e_basis_calc), Write(matrix_tex))
        self.wait(2)

        ghost_vector = vector_new.copy().set_opacity(0.9)
        self.add(ghost_vector)

        qn = np.array([1/np.sqrt(2), 1/np.sqrt(2)])
        qnt = qn.T

        new_A = qn @ sheer_matrix @ qn

        matrix_tex_2 = MathTex(r"A^{\hat{e}^1} = Q^{-1}_nAQ_n").next_to(matrix_tex,DOWN, aligned_edge=LEFT).add_background_rectangle()
        new_matrix_tex = MathTex(rf"A^{{\hat{{e}}^1}} = \begin{{bmatrix}} {new_A: .1f} \end{{bmatrix}}").add_background_rectangle().next_to(matrix_tex_2, DOWN, aligned_edge=LEFT)


        self.play(Write(matrix_tex_2))
        self.wait(2)
        self.play(Write(new_matrix_tex))
        self.wait(2)

        final_v_vector = Vector(new_A*v1_basis*3, color=ORANGE)
        final_ghost_vector = sheer_matrix @ (v1_basis*3)

        line = always_redraw(lambda : DashedLine(start=vector_new.get_end(), end=ghost_vector.get_end(), color=YELLOW).set_opacity(0.5))
        self.add(line)
        self.play(
            Transform(vector_new, final_v_vector, run_time=3),
            ApplyMatrix(sheer_matrix, plane, run_time=3),
            ApplyMatrix(sheer_matrix, ghost_vector, run_time=3)
        )
        self.wait(2)
        
        # self.play(
        #     FadeOut(vector_new_2, scale = 0.5),
        #     FadeOut(v2),
        #     FadeOut(line_project),
        #     FadeOut(ghost_vector),
        #     # FadeOut(basis_i),
        #     # FadeOut(basis_j),
        #     # FadeOut(basis_x_label),
        #     # FadeOut(basis_y_label),
        #     FadeOut(v1_basis_vector),
        #     FadeOut(basis_e_label),
        #     FadeOut(span_line),
        #     # FadeOut(span_text),
        #     # FadeOut(qn_text),
        #     # FadeOut(e1_basis_text),
        #     FadeOut(v2_e_basis),
        #     FadeOut(v2_e_basis_calc),
        #     FadeOut(v2_final),
        # )

        # self.play(
        #     FadeIn(vector_new)
        # )
        # self.wait(2)

        # sheer_matrix= np.array([[1,1.3],[0.1,1]])

        # matrix_tex = MathTex(r"A^{ij} = \begin{bmatrix} 1 & 1.3 \\ 0.1 & 1 \end{bmatrix}").next_to(e1_basis_text, DOWN, aligned_edge=LEFT).add_background_rectangle()
        # self.play(Write(matrix_tex))






