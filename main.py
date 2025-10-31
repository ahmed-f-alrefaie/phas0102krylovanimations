from manim import *

import numpy as np
from scipy.sparse import coo_matrix




class MatrixTransform(Scene):
    def construct(self):
        dot = Dot(ORIGIN)
        arrow = Vector([2, 2])


        numberplane = NumberPlane([-20,20, 1], [-20,20,1])
        origin_text = Tex('(0, 0)').next_to(dot, DOWN)
        tip_text = Tex('(2, 2)').next_to(arrow.get_end(), RIGHT)

        def updater(mob):
            mob.become(Tex(f'({arrow.get_end()[0]:.1f}, {arrow.get_end()[1]:.1f})'))
            mob.next_to(arrow.get_end(), RIGHT)

        tip_text.add_updater(updater)

        tip_text.z_index = 1
        origin_text.z_index = 1
            
            

        matrix = [[1,0], [0,1]]

        matrix_shear = np.array([[1,1.2],[0.1,1]])

        matrix_label = Tex("A =")

        matrix_mob = Matrix(matrix, 
                            include_background_rectangle=True,
                            ).next_to(matrix_label, RIGHT)
        matrix_mob.z_index = 1
        matrix_label.z_index = 1
        matrix_group = VGroup(matrix_label, matrix_mob)
        matrix_group

        # self.play(Write(matrix_label), Create(matrix_mob))

        vector_label = Tex("x =")
        vector_mob = Matrix([[2], [2]], 
                            include_background_rectangle=True,
                            add_background_rectangles_to_entries=True,
                            ).next_to(vector_label, RIGHT)
        vector_group = VGroup(vector_label, vector_mob)

        vector_group.z_index = 1

        b = np.array([2,2])

        vector_b_label = Tex("Ax = ")
        vector_b_mob = Matrix([[b[0]], [b[1]]], 
                            include_background_rectangle=True,
                            add_background_rectangles_to_entries=True,
                            ).next_to(vector_b_label, RIGHT)
        vector_b_group = VGroup(vector_b_label, vector_b_mob)
        
        vector_b_group.z_index = 1

        all_group = VGroup(matrix_group, vector_group, vector_b_group).arrange(DOWN)

        
        self.play(Create(all_group))
        self.wait(2)

        self.play(all_group.animate.to_corner(UP + LEFT))

        self.play(
            Create(numberplane),
            Create(dot),
            Create(arrow),
            Create(origin_text),
            Create(tip_text)
        )


        self.wait(2)


        # Update matrix and vector
        matrix_2 = np.array([[1,1.3],[0.1,1]])

        new_vector = matrix_2 @ np.array([2,2])
        vector_mob_2 = Matrix([[new_vector[0]], [new_vector[1]]], 
                            include_background_rectangle=True,
                            add_background_rectangles_to_entries=True,
                            ).next_to(vector_b_label, RIGHT)
        matrix_mob_2 = Matrix(matrix_2, 
                            include_background_rectangle=True,
                            ).next_to(matrix_label, RIGHT)
        


        self.play(Transform(matrix_mob, matrix_mob_2),
                  Transform(vector_b_mob, vector_mob_2)
        )
        
        inverse_matrix_2 = np.linalg.inv(matrix_2)
        for n in range(4):
            self.play(
                numberplane.animate.apply_matrix(matrix_2),
                arrow.animate.apply_matrix(matrix_2),
                
            )

            self.wait(2)
            self.play(
                numberplane.animate.apply_matrix(inverse_matrix_2),
                arrow.animate.apply_matrix(inverse_matrix_2),
            )
            self.wait(2)




