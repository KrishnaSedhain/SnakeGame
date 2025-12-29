from __future__ import annotations

import random
from turtle import Turtle


class Food(Turtle):
    """Food for the snake game. Spawns on the same grid as the snake."""

    def __init__(self, wall_limit: int = 290, step: int = 20) -> None:
        super().__init__()
        self.wall_limit = wall_limit
        self.step = step

        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)
        self.color("blue")
        self.speed("fastest")

        self.refresh()

    def refresh(self) -> None:
        # Keep food inside borders and aligned to the movement grid.
        max_coord = self.wall_limit - (self.wall_limit % self.step)

        x = random.randrange(-max_coord, max_coord + 1, self.step)
        y = random.randrange(-max_coord, max_coord + 1, self.step)
        self.goto(x, y)
