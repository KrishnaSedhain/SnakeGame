"""Snake logic."""

from __future__ import annotations

from dataclasses import dataclass
from turtle import Turtle
from typing import List, Tuple

# Movement/grid constants
MOVE_DISTANCE = 20

UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

STARTING_POSITIONS: List[Tuple[int, int]] = [(0, 0), (-20, 0), (-40, 0)]


@dataclass(frozen=True)
class SnakeStyle:
    shape: str = "square"
    color: str = "white"


class Snake:
    def __init__(self, style: SnakeStyle | None = None) -> None:
        self._style = style or SnakeStyle()
        self.segments: List[Turtle] = []
        self._create()
        self.head: Turtle = self.segments[0]

    def _create(self) -> None:
        for pos in STARTING_POSITIONS:
            self._add_segment(pos)

    def _add_segment(self, position: Tuple[float, float]) -> None:
        segment = Turtle(self._style.shape)
        segment.color(self._style.color)
        segment.penup()
        segment.goto(position)
        self.segments.append(segment)

    def extend(self) -> None:
        """Add one segment to the tail."""
        self._add_segment(self.segments[-1].position())

    def move(self) -> None:
        # Move tail -> head
        for idx in range(len(self.segments) - 1, 0, -1):
            self.segments[idx].goto(self.segments[idx - 1].position())
        self.head.forward(MOVE_DISTANCE)

    # Direction methods prevent 180-degree turns
    def up(self) -> None:
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self) -> None:
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self) -> None:
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self) -> None:
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
