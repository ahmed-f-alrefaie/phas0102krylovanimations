from manim import *

import numpy as np

class KrylovVectorDep(VectorScene):

    def construct(self):

        sheer_matrix= np.array([[1,1.3],[0.1,1]])

        eigvalues, eignvec = np.linalg.eig(sheer_matrix)

        #x = np.array([0.0,1])

        b = np.array([-1.0,1])

        b_2 = sheer_matrix @ b


        dot = Dot(ORIGIN) 
        eigen_arrow_1 = Vector(eignvec[:,0]*eigvalues[0], color=RED)
        eigen_arrow_2 = Vector(eignvec[:,1]*eigvalues[1], color=GREEN)

        bvec = Vector(b, color=PURPLE)
        bvec_2 = Vector(b_2, color=BLUE)



        numberplane = NumberPlane([-10,10, 1], [-10,10,1]).add_coordinates()
        origin_text = Tex('$(0, 0)$').next_to(dot, DOWN)
        tip_1_text = Tex(f'$({eigen_arrow_1.get_end()[0]:.1f}, {eigen_arrow_1.get_end()[1]:.1f})$').next_to(eigen_arrow_1.get_end(), RIGHT)
        tip_2_text = Tex(f'({eigen_arrow_2.get_end()[0]:.1f}, {eigen_arrow_2.get_end()[1]:.1f})').next_to(eigen_arrow_2.get_end(), LEFT)
        tip_b_text = Tex(f'b').add_background_rectangle().next_to(bvec.get_end(), RIGHT)
        tip_b_text.z_index = 1
        tip_b_2_text = Tex(f'$Ab$').add_background_rectangle().next_to(bvec_2.get_end(), RIGHT)
        tip_b_2_text.z_index = 1
    

        n_iter = 0
        def updater_1(mob, vec, iter_offset=0):
            true_iter = n_iter + iter_offset
            text = "$b$"
            if true_iter > 1:
                text = rf'$A^{true_iter} b$'
            elif true_iter == 1:
                text = rf'$A b$'

            mob.become(Tex(text).add_background_rectangle())
            mob.next_to(vec.get_end(), RIGHT)
        # def updater_2(mob):
        #     mob.become(Tex(f'({eigen_arrow_2.get_end()[0]:.1f}, {eigen_arrow_2.get_end()[1]:.1f})'))
        #     mob.next_to(eigen_arrow_2.get_end(), LEFT)

        tip_b_text.add_updater(lambda mob,vec=bvec, n=0: updater_1(mob, vec, n))
        tip_b_2_text.add_updater(lambda mob, vec=bvec_2, n=1: updater_1(mob, vec, n))




        tip_1_text.z_index = 1
        tip_2_text.z_index = 1

        origin_text.z_index = 1

        self.add(numberplane, dot, origin_text, eigen_arrow_1, eigen_arrow_2, tip_1_text, tip_2_text, tip_b_text, bvec)
        self.add(bvec, bvec_2, tip_b_2_text)
        self.moving_mobjects.append(bvec)
        self.moving_mobjects.append(bvec_2)
        current_b = b.copy()
        current_b_2 = b_2.copy()


        nvecs = 20

        n_vectors = 20
        vectors = []

        def vector_updater(mob, a, b, vec_1, vec_2):
            vec = a*vec_1.get_end() + b*vec_2.get_end()
            mob.become(Vector(vec, color=YELLOW).set_opacity(0.2))


        for i in range(n_vectors):
            a = np.random.uniform(-1,1)
            b = np.random.uniform(-1,1)
            vec = a*bvec.get_end() + b*bvec_2.get_end()
            new_vector = Vector(vec, color=YELLOW).set_opacity(0.2)
            new_vector.z_index = -1
            new_vector.add_updater(lambda mob, a=a, b=b, vec_1=bvec, vec_2=bvec_2: vector_updater(mob, a, b, vec_1, vec_2))
            vectors.append(new_vector)

        self.play(*[GrowArrow(v) for v in vectors], run_time=2)
        self.wait(2)



        for n in range(5):
            

            new_vector = sheer_matrix @ current_b
            current_b = new_vector
            current_b_2 = sheer_matrix @ current_b_2
            
            new_bvec = Vector(new_vector, color=PURPLE)
            new_bvec_2 = Vector(current_b_2, color=BLUE)



            self.play(
                # Transform just the values
                Transform(bvec, new_bvec),
                Transform(bvec_2, new_bvec_2),
                run_time=3
            )
            bvec.become(new_bvec)
            bvec_2.become(new_bvec_2)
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
