from manim import *

import numpy as np


class Eigenvectors(Scene):
    def construct(self):

        sheer_matrix= np.array([[1,1.3],[0.1,1]])

        eigvalues, eignvec = np.linalg.eig(sheer_matrix)




        dot = Dot(ORIGIN) 
        eigen_arrow_1 = Vector(eignvec[:,0])
        eigen_arrow_2 = Vector(eignvec[:,1])





        numberplane = NumberPlane([-20,20, 1], [-20,20,1])
        origin_text = Tex('(0, 0)').next_to(dot, DOWN)
        tip_1_text = Tex(f'({eigen_arrow_1.get_end()[0]:.1f}, {eigen_arrow_1.get_end()[1]:.1f})').next_to(eigen_arrow_1.get_end(), RIGHT)
        tip_2_text = Tex(f'({eigen_arrow_2.get_end()[0]:.1f}, {eigen_arrow_2.get_end()[1]:.1f})').next_to(eigen_arrow_2.get_end(), LEFT)

        def updater_1(mob):
            mob.become(Tex(f'({eigen_arrow_1.get_end()[0]:.1f}, {eigen_arrow_1.get_end()[1]:.1f})'))
            mob.next_to(eigen_arrow_1.get_end(), RIGHT)
        def updater_2(mob):
            mob.become(Tex(f'({eigen_arrow_2.get_end()[0]:.1f}, {eigen_arrow_2.get_end()[1]:.1f})'))
            mob.next_to(eigen_arrow_2.get_end(), LEFT)

        tip_1_text.add_updater(updater_1)
        tip_2_text.add_updater(updater_2)

        tip_1_text.z_index = 1
        tip_2_text.z_index = 1

        origin_text.z_index = 1

        self.add(numberplane, dot, origin_text, eigen_arrow_1, eigen_arrow_2, tip_1_text, tip_2_text)

        self.wait(5)

        print()

        for n in range(5):
            self.play(
                ApplyMatrix(sheer_matrix, numberplane),
                ApplyMatrix(sheer_matrix*2, eigen_arrow_1),
                ApplyMatrix(sheer_matrix, eigen_arrow_2),
                run_time=3
            )

            inverse_sheer = np.linalg.inv(sheer_matrix)
            self.wait(1)
            self.play(
                ApplyMatrix(inverse_sheer, numberplane),
                ApplyMatrix(inverse_sheer, eigen_arrow_1),
                ApplyMatrix(inverse_sheer, eigen_arrow_2),
                run_time=3
            )
            self.wait(1)



