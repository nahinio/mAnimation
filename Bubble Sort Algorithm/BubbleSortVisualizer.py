from manim import *

class BubbleSortVisualizer(Scene):
    def construct(self):
        data = [5, 3, 8, 4, 2, 7, 1, 6]

        squares = VGroup(*[
            Square(side_length=1)
            .set_fill(BLUE, opacity=0.5)
            .set_stroke(WHITE, width=2)
            .move_to(RIGHT * i * 1.2)
            for i in range(len(data))
        ])
        numbers = VGroup(*[
            Text(str(num), font_size=36).move_to(sq)
            for num, sq in zip(data, squares)
        ])
        elements = VGroup(*[VGroup(sq, num) for sq, num in zip(squares, numbers)])

        elements.move_to(ORIGIN)

        title = Text("Bubble Sort", font_size=48).to_edge(UP)
        self.play(Write(title))
        self.play(FadeIn(elements, shift=UP))
        self.wait(1)

        n = len(data)
        for i in range(n):
            pass_label = Text(f"Iteration {i+1}", font_size=36, color=YELLOW).to_edge(DOWN)
            self.play(FadeIn(pass_label))

            for j in range(n - i - 1):
                self.play(
                    elements[j][0].animate.set_fill(ORANGE, opacity=0.8),
                    elements[j+1][0].animate.set_fill(ORANGE, opacity=0.8),
                    run_time=0.3
                )

                if data[j] > data[j+1]:
                    data[j], data[j+1] = data[j+1], data[j]
                    self.play(
                        elements[j].animate.shift(RIGHT * 1.2),
                        elements[j+1].animate.shift(LEFT * 1.2),
                        run_time=0.5
                    )
                    elements[j], elements[j+1] = elements[j+1], elements[j]

                self.play(
                    elements[j][0].animate.set_fill(BLUE, opacity=0.5),
                    elements[j+1][0].animate.set_fill(BLUE, opacity=0.5),
                    run_time=0.3
                )

            elements[n - i - 1][0].set_fill(GREEN, opacity=0.7)
            self.play(FadeOut(pass_label), run_time=0.3)

        # Final highlight
        self.play(*[el[0].animate.set_fill(GREEN, opacity=0.7) for el in elements])
        done_label = Text("Sorting Complete!", font_size=40, color=GREEN).next_to(title, DOWN)
        self.play(Write(done_label))
        self.wait(2)
