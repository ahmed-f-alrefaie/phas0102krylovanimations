from manim import *

import numpy as np


class ChangeOfBasis(Scene):

    def construct(self):
        
        # Number line

        numberline = NumberLine(include_numbers=True)

        # Vectors in standard basis
        v1 = np.array([1, 0])

        vector_1 = Vector(v1, color=BLUE)
        
        vector_3_basis = Vector(np.array([3, 0]), color=PURPLE)

        self.play(Create(numberline))

        self.wait(1)

        self.play(Create(vector_1))

        self.wait(1)

        self.play(GrowArrow(vector_3_basis), runtime=2)

        self.wait(2)

        v3coord = MathTex(r"(3)").add_background_rectangle().next_to(vector_3_basis.get_end(), RIGHT)

        self.play(Write(v3coord))

        self.wait(2)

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


        self.play(Transform(numberline, span_line), 
                Transform(vector_1, v1_basis_vector),
                Transform(vector_3_basis, vector_new),
                FadeOut(v3coord),
                  Create(plane),
                  Create(basis_i),
                  Create(basis_j),
                  Create(basis_x_label),
                Create(basis_y_label),
        )
        self.wait(2)

        self.play(
            Create(basis_e_label)
        )

        span_text = MathTex(r"\text{Span}\{\hat{e}_1\}").add_background_rectangle().to_corner(UR)
        self.play(Wiggle(span_line))
        self.play(Write(span_text))

        self.wait(2)

        self.play(Wiggle(v1_basis_vector))
        self.wait(1)
        self.play(Wiggle(vector_new))
        coordinate_basis = MathTex(r"\vec{v}^{\hat{e}_1} = [3]")
        coordinate_basis.add_background_rectangle()
        coordinate_basis.next_to(vector_new.get_end(), RIGHT)

        self.play(Write(coordinate_basis))
        self.wait(2)

        # Wiggle the i,j basis vector
        self.play(
            Wiggle(basis_i),
            Wiggle(basis_j)
        )

        self.wait(2)
        # Q_n = [e1....en]
        qn_text = MathTex(r"Q_n = [\hat{e}_1 \ \hat{e}_2 \ ... \ \hat{e}_n]").add_background_rectangle().to_corner(UL)

        self.play(Write(qn_text))
        self.wait(2)
        #e1_basis_text = MathTex(r"\hat{e}_1 =  \begin{bmatrix} \frac{1}{\sqrt{2}} \\ \frac{1}{\sqrt{2}} \end{bmatrix}").add_background_rectangle().next_to(qn_text, DOWN, aligned_edge=LEFT)


        e1_basis_text = MathTex(r"Q_n = \hat{e}_1 =  \begin{bmatrix} \frac{1}{\sqrt{2}} \\ \frac{1}{\sqrt{2}} \end{bmatrix}").add_background_rectangle().next_to(qn_text, DOWN, aligned_edge=LEFT)
        self.play(Write(e1_basis_text))

        self.wait(2)



        v = MathTex(r"\vec{v}^{ij} = Q_n\vec{v}^{\hat{e}} = 3\begin{bmatrix} \frac{1}{\sqrt{2}} \\ \frac{1}{\sqrt{2}} \end{bmatrix}").add_background_rectangle().next_to(e1_basis_text, DOWN, aligned_edge=LEFT)
        self.play(Write(v))
        v_final = MathTex(r"\vec{v}^{ij} \approx (2.12, 2.12)").add_background_rectangle().next_to(v, DOWN, aligned_edge=LEFT)
        self.play(Write(v_final))
        self.play(Wiggle(vector_new))
        self.wait(2)
        self.play(

            FadeOut(vector_new, scale = 0.5),
            FadeOut(vector_3_basis, scale = 0.5),
            FadeOut(coordinate_basis),

            FadeOut(v),
            FadeOut(v_final),
        )

        vector_new_2 = Vector(np.array([3, 0.5]), color=PURPLE)

        self.play(GrowArrow(vector_new_2), runtime=2)
        self.wait(2)
        self.play(
            Wiggle(basis_i),
            Wiggle(basis_j)
        )
        self.wait(2)

        v2 = MathTex(r"\vec{v}^{ij} = [3,0.5]").add_background_rectangle().next_to(vector_new_2.get_end(), RIGHT)

        self.play(Write(v2))

        self.wait(2)
        self.play(
            Wiggle(span_line)
        )
        self.wait(2)

        v2_e_basis = MathTex(r"\vec{v}^{\hat{e}} = Q_n^{-1}\vec{v}^{ij}").add_background_rectangle().next_to(e1_basis_text, DOWN, aligned_edge=LEFT)
        self.play(Write(v2_e_basis))
        self.wait(2)

        Qm1 = np.array([[1/np.sqrt(2), 1/np.sqrt(2)]])

        v2_e_basis_calc = MathTex(r"Q^{-1} = [\frac{1}{\sqrt{2}} \frac{1}{\sqrt{2}}]").add_background_rectangle().next_to(v2_e_basis, DOWN, aligned_edge=LEFT)

        self.play(Write(v2_e_basis_calc))

        v2_final = MathTex(r"\vec{v}^{\hat{e}} = [\frac{1}{\sqrt{2}} \frac{1}{\sqrt{2}}]\begin{bmatrix} 3 \\ 0.5 \end{bmatrix} \approx 2.47").add_background_rectangle().next_to(v2_e_basis_calc, DOWN, aligned_edge=LEFT)

        self.play(Write(v2_final))        

        new_vector_e1 = Vector(2.47*v1_basis, color=ORANGE)

        new_coordinate_basis = MathTex(r"\vec{v}^{\hat{e}_1} = [2.47]")
        new_coordinate_basis.add_background_rectangle()
        new_coordinate_basis.next_to(new_vector_e1.get_end(), RIGHT)

        self.play(Wiggle(span_line))

        ghost_vector = vector_new_2.copy().set_opacity(0.3)
        line_project = DashedLine(start=new_vector_e1.get_end(), end=ghost_vector.get_end(), color=YELLOW).set_opacity(0.5)
        
        self.add(ghost_vector)

        self.play(Transform(vector_new_2, new_vector_e1), 
                  Transform(v2, new_coordinate_basis),
                  FadeIn(line_project)
         )
        

        self.wait(2)




