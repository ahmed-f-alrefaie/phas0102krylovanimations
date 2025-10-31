from manim import *

import numpy as np



class KrylovVector(VectorScene):

    def construct(self):

        sheer_matrix= np.array([[1,1.3],[0.1,1]])

        eigvalues, eignvec = np.linalg.eig(sheer_matrix)

        #x = np.array([0.0,1])

        b = np.array([-1.0,1])


        dot = Dot(ORIGIN) 
        eigen_arrow_1 = Vector(eignvec[:,0]*eigvalues[0], color=RED)
        eigen_arrow_2 = Vector(eignvec[:,1]*eigvalues[1], color=GREEN)

        bvec = Vector(b, color=YELLOW)



        numberplane = NumberPlane([-10,10, 1], [-10,10,1]).add_coordinates()
        origin_text = Tex('$(0, 0)$').next_to(dot, DOWN)
        tip_1_text = Tex(f'$({eigen_arrow_1.get_end()[0]:.1f}, {eigen_arrow_1.get_end()[1]:.1f})$').next_to(eigen_arrow_1.get_end(), RIGHT)
        tip_2_text = Tex(f'({eigen_arrow_2.get_end()[0]:.1f}, {eigen_arrow_2.get_end()[1]:.1f})').next_to(eigen_arrow_2.get_end(), LEFT)
        tip_b_text = Tex(f'b').next_to(bvec.get_end(), RIGHT)
        n_iter = 0
        def updater_1(mob):
            text = "$b$"
            if n_iter > 1:
                text = rf'$A^{n_iter} b$'
            elif n_iter == 1:
                text = rf'$A b$'

            mob.become(Tex(text))
            mob.next_to(bvec.get_end(), RIGHT)
        # def updater_2(mob):
        #     mob.become(Tex(f'({eigen_arrow_2.get_end()[0]:.1f}, {eigen_arrow_2.get_end()[1]:.1f})'))
        #     mob.next_to(eigen_arrow_2.get_end(), LEFT)

        tip_b_text.add_updater(updater_1)




        tip_1_text.z_index = 1
        tip_2_text.z_index = 1

        origin_text.z_index = 1

        self.add(numberplane, dot, origin_text, eigen_arrow_1, eigen_arrow_2, tip_1_text, tip_2_text, tip_b_text, bvec)
        self.add(bvec)
        self.moving_mobjects.append(bvec)
        current_b = b.copy()
        for n in range(5):
            

            new_vector = sheer_matrix @ current_b
            current_b = new_vector
            new_bvec = Vector(new_vector, color=YELLOW)

            self.play(
                # Transform just the values
                Transform(bvec, new_bvec),
                run_time=3
            )
            bvec.become(new_bvec)
            n_iter += 1
    





        # self.wait(5)

        # print()

        # for n in range(5):
        #     self.play(
        #         ApplyMatrix(sheer_matrix, numberplane),
        #         ApplyMatrix(sheer_matrix, eigen_arrow_1),
        #         ApplyMatrix(sheer_matrix, eigen_arrow_2),
        #         run_time=3
        #     )

        #     inverse_sheer = np.linalg.inv(sheer_matrix)
        #     self.wait(1)
        #     self.play(
        #         ApplyMatrix(inverse_sheer, numberplane),
        #         ApplyMatrix(inverse_sheer, eigen_arrow_1),
        #         ApplyMatrix(inverse_sheer, eigen_arrow_2),
        #         run_time=3
        #     )
        #     self.wait(1)
