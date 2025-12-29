"""Scoreboard UI."""

from __future__ import annotations

from dataclasses import dataclass
from turtle import Turtle


@dataclass(frozen=True)
class ScoreStyle:
    color: str = "white"
    alignment: str = "center"
    font: tuple = ("Arial", 24, "normal")
    helper_font: tuple = ("Arial", 16, "normal")
    y_pos: int = 270


class Scoreboard(Turtle):
    def __init__(self, style: ScoreStyle | None = None) -> None:
        super().__init__()
        self._style = style or ScoreStyle()

        self.score = 0
        self.color(self._style.color)
        self.penup()
        self.hideturtle()

        self.goto(0, self._style.y_pos)
        self._draw()

    def _draw(self) -> None:
        self.clear()
        self.write(
            f"Score: {self.score}",
            align=self._style.alignment,
            font=self._style.font,
        )

    def increment(self) -> None:
        self.score += 1
        self._draw()

    def game_over(self) -> None:
        self.goto(0, 0)
        self.write("GAME OVER", align=self._style.alignment, font=self._style.font)
        self.goto(0, -30)
        self.write(
            "Press 'r' to restart or 'q' to quit",
            align=self._style.alignment,
            font=self._style.helper_font,
        )
