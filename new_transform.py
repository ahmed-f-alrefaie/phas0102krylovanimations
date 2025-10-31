from manim import *

import numpy as np

class EigenVectorTransform(LinearTransformationScene):

    def __init__(self, 
    ):
        super().__init__(
            show_coordinates=True,
            leave_ghost_vectors=False,
            show_basis_vectors=False,
            include_background_plane=False,
        )

    def construct(self):
        sheer_matrix= np.array([[1,1.3],[0.1,1]])

        matrix_tex = MathTex(r"A = \begin{bmatrix} 1 & 1.3 \\ 0.1 & 1 \end{bmatrix}").to_corner(UL).add_background_rectangle()

        eigenv, eignvec = np.linalg.eig(sheer_matrix)

        dot = Dot(ORIGIN)
        vect1 = self.get_vector(eignvec[:,0], color=YELLOW)
        vect2 = self.get_vector(eignvec[:,1], color=GREEN)
        rand_vec = self.get_vector(np.array([0,1]), color=RED)
        self.moving_vectors.append(vect1)
        self.moving_vectors.append(vect2)
        self.moving_vectors.append(rand_vec)
        # vect1 = self.add_vector(vect1)
        # vect2 = self.add_vector(vect2)
        vect1_coords = always_redraw(lambda: MathTex(f'({vect1.get_end()[0]:.1f}, {vect1.get_end()[1]:.1f})').next_to(vect1.get_end(), RIGHT))
        vect2_coords = always_redraw(lambda: MathTex(f'({vect2.get_end()[0]:.1f}, {vect2.get_end()[1]:.1f})').next_to(vect2.get_end(), LEFT))

        # def updater_1(mob):
        #     mob.become(MathTex(f'({vect1.get_end()[0]:.1f}, {vect1.get_end()[1]:.1f}) |{np.linalg.norm(np.array(vect1.get_end())):.1f}|'))
        #     mob.next_to(vect1.get_end(), RIGHT)
        # def updater_2(mob):
        #     mob.become(MathTex(f'({vect2.get_end()[0]:.1f}, {vect2.get_end()[1]:.1f}) |{np.linalg.norm(np.array(vect2.get_end())):.1f}|'))
        #     mob.next_to(vect2.get_end(), LEFT)

        # vect1_coords.add_updater(updater_1)
        # vect2_coords.add_updater(updater_2)
        
        # self.add_moving_mobject(vect1)
        # self.add_moving_mobject(vect2)
        # self.add_moving_mobject(rand_vec)
        self.add_transformable_mobject(vect1,vect2, rand_vec)
        
        # self.add_moving_mobject(vect2)
        self.add_background_mobject(dot, matrix_tex)
        # self.add_moving_mobject(vect1_coords, vect2_coords)


        # self.add_transformable_label(vect1, vect1_coords)
        # self.add_transformable_label(vect2, vect2_coords)
        # self.play(Write(vect1_coords), Write(vect2_coords))
        self.wait(1)
        


        for n in range(5):
            self.apply_matrix(sheer_matrix, run_time=3)
            self.wait(1)
            self.apply_inverse(sheer_matrix, run_time=3)
            self.wait(1)

        