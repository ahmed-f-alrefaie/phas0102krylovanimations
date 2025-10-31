from manim import *

import numpy as np


class Span3D(ThreeDScene):

    def construct(self):
        axes = ThreeDAxes(
            # x_range = [-3,3,1],
            # y_range = [-3,3,1],
            # z_range = [-3,3,1],
            # x_length = 6,
            # y_length = 6,
            # z_length = 6,
        )

        vec_1 = Arrow3D(start=ORIGIN, end=np.array([1,0.5,0.2]), color=RED)
        vec_2 = Arrow3D(start=ORIGIN, end=np.array([-0.1,-0.5,1]), color=GREEN)
        
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        self.add(axes, vec_1, vec_2)
        self.begin_ambient_camera_rotation(rate=0.1)
        self.wait(1)


        plane = Surface(
            lambda u, v: u*vec_1.get_end() + v*vec_2.get_end(),
            u_range = [-10,10],
            v_range = [-10,10],
            checkerboard_colors = [GRAY_D, GRAY_E],
            resolution = (15,15)
        ).set_opacity(0.5)

        self.wait(3)

        # self.begin_ambient_camera_rotation(rate=0.1)
        # self.wait(1)

        n_vectors = 4
        vectors = []
        for i in range(n_vectors):
            a = np.random.uniform(-3,3)
            b = np.random.uniform(-3,3)
            vec = a*vec_1.get_end() + b*vec_2.get_end()
            new_vector = Arrow3D(start=ORIGIN, end=vec, color=YELLOW).set_opacity(0.3)
            vectors.append(new_vector)

        vgroup = VGroup(*vectors)
        self.play(Create(vgroup), run_time=1)
        self.wait(1)

        self.play(Create(plane), run_time=2)


        self.wait(5)
        self.stop_ambient_camera_rotation()
   

        # # Create ghost vectors for basis vectors
        # ghost_i = Vector(np.array([2,0]), color=RED).set_opacity(0.6)
        # # Ghost vector for j, origin at end of ghost_i
        # ghost_j = Vector(np.array([0,3]), color=GREEN).set_opacity(0.6).shift(ghost_i.get_end())
        
        # self.play(GrowArrow(ghost_i))
        # self.play(GrowArrow(ghost_j))


        # v_vector_text = MathTex(r"\vec{v} = \begin{bmatrix} 2 \\ 3 \end{bmatrix} = 2\hat{i} + 3\hat{j} ").add_background_rectangle().to_corner(DL)

        # self.play(Write(v_vector_text))


