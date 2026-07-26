from manim import *

class Name(Scene):
    def construct(self):
        t1 = Text("EoE", font = "Sentient").scale(2)
        t2 = Text("Epochs of Eternity", font = "Sentient").scale(2)

        self.play(Write(t1))

        self.play(ReplacementTransform(t1[0], t2[:6]), run_time = 0.75)
        self.play(ReplacementTransform(t1[1], t2[6:8]), t1[2].animate.shift(RIGHT*0.75), run_time = 0.75)
        self.play(ReplacementTransform(t1[2], t2[8:]), run_time = 0.75)

        w1 = t2[:6]
        w2 = t2[6:8]
        w3 = t2[8:]

        self.add(w1,w2,w3)
        self.play(
            w1.animate.to_edge(UL),
            w3.animate.to_edge(DR),
            w2.animate.move_to(ORIGIN)
        )
        u1 = Underline(w1, color = RED)
        u2 = Underline(w2, color = RED)
        u3 = Underline(w3, color = RED)


        self.play(GrowFromCenter(u1), ShowPassingFlashWithThinningStrokeWidth(w1))

        for i in range(len(w1)):
            self.play(ShrinkToCenter(w1[i]), run_time = 0.15)

        self.play(ReplacementTransform(u1,u2), ShowPassingFlashWithThinningStrokeWidth(w2))

        for i in range(len(w2)):
            self.play(ShrinkToCenter(w2[i]), run_time = 0.15)

        self.play(ReplacementTransform(u2,u3), ShowPassingFlashWithThinningStrokeWidth(w3))

        for i in range(len(w3)):
            self.play(ShrinkToCenter(w3[i]), run_time = 0.15)

        name = Text("Epochs of Eternity", font="Sentient").scale(2)
        
        u4 = Underline(name, color=GREEN, sheen_factor=-0.5)

        self.add(name)

        self.play(ReplacementTransform(u3, u4))

        for i in range(len(name)):
            self.play(GrowFromCenter(name[i]), run_time=0.1)

        self.play(
            Flash(name[-1].get_top(), color=GREEN, line_length=0.8, num_lines=15)
)

        self.wait(3)