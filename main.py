"""Snake Game (Turtle)

Run: python3 main.py

Controls:
- Arrow keys: move
- R: restart (after game over)
- Q: quit
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from turtle import Screen

from food import Food
from scoreboard import Scoreboard
from snake import Snake, MOVE_DISTANCE


@dataclass
class GameConfig:
    screen_size: int = 600
    bg_color: str = "black"
    title: str = "Snake Game"
    tick_seconds: float = 0.10

    # Collision distances
    food_collision_distance: int = 15
    tail_collision_distance: int = 10

    def wall_limit(self) -> int:
        """
        Visible edge is +/- screen_size/2.
        Snake is a MOVE_DISTANCE x MOVE_DISTANCE square, so its center can go
        up to edge - half_block without visually touching the wall.
        """
        half_block = MOVE_DISTANCE // 2  # 10 if MOVE_DISTANCE=20
        return (self.screen_size // 2) - half_block


class SnakeGame:
    def __init__(self, screen: Screen, config: GameConfig | None = None) -> None:
        self.screen = screen
        self.config = config or GameConfig()

        self.snake: Snake | None = None
        self.food: Food | None = None
        self.scoreboard: Scoreboard | None = None

        self._running = False
        self._game_over = False

        self._setup_screen()
        self._bind_global_keys()

    def _setup_screen(self) -> None:
        size = self.config.screen_size
        self.screen.setup(width=size, height=size)
        self.screen.bgcolor(self.config.bg_color)
        self.screen.title(self.config.title)
        self.screen.tracer(0)

    def _bind_global_keys(self) -> None:
        self.screen.listen()
        self.screen.onkey(self.quit, "q")
        self.screen.onkey(self.restart, "r")

    def start(self) -> None:
        self._reset_world()
        self._running = True
        self._game_over = False
        self._loop()

    def _reset_world(self) -> None:
        # Clear previous turtles/drawings but keep the window alive
        self.screen.clear()
        self._setup_screen()
        self._bind_global_keys()

        self.snake = Snake()
        self.food = Food(wall_limit=self.config.wall_limit(), step=MOVE_DISTANCE)
        self.scoreboard = Scoreboard()

        # Movement keys depend on the current snake instance
        self.screen.onkey(self.snake.up, "Up")
        self.screen.onkey(self.snake.down, "Down")
        self.screen.onkey(self.snake.left, "Left")
        self.screen.onkey(self.snake.right, "Right")

    def _loop(self) -> None:
        assert self.snake and self.food and self.scoreboard

        limit = self.config.wall_limit()

        while self._running:
            self.screen.update()
            time.sleep(self.config.tick_seconds)
            self.snake.move()

            # Food collision
            if self.snake.head.distance(self.food) < self.config.food_collision_distance:
                self.food.refresh()
                self.snake.extend()
                self.scoreboard.increment()

            # Wall collision (using corrected limit)
            x, y = self.snake.head.xcor(), self.snake.head.ycor()
            if abs(x) > limit or abs(y) > limit:
                self._end_game()
                break

            # Tail collision (skip head)
            for segment in self.snake.segments[1:]:
                if self.snake.head.distance(segment) < self.config.tail_collision_distance:
                    self._end_game()
                    break

            if self._game_over:
                break

    def _end_game(self) -> None:
        assert self.scoreboard is not None
        self._running = False
        self._game_over = True
        self.scoreboard.game_over()

    def restart(self) -> None:
        if not self._game_over:
            return
        self.start()

    def quit(self) -> None:
        self._running = False
        self.screen.bye()


def main() -> None:
    screen = Screen()
    game = SnakeGame(screen)
    game.start()
    screen.mainloop()


if __name__ == "__main__":
    main()
