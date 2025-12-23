from random import choice, randint

import pygame as pg

SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE
START_POSITION = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

BLUE_COLOR = (93, 216, 228)
RED_COLOR = (255, 0, 0)
GREEN_COLOR = (0, 255, 0)
BLACK_COLOR = (0, 0, 0)
WHITE = (255, 255, 255)

BOARD_BACKGROUND_COLOR = BLACK_COLOR
BORDER_COLOR = BLUE_COLOR
APPLE_COLOR = RED_COLOR
SNAKE_COLOR = GREEN_COLOR

screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
pg.display.set_caption('Змейка')
clock = pg.time.Clock()


class GameObject:
    """Родительский класс объекта."""

    def __init__(self, body_color=None, position=START_POSITION):
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Метод класса который отрисовывает объект."""
        raise NotImplementedError(f'Метод "draw": {type(self).__name__}')

    def rect(self, stroke_color, position, width=None):
        """Метод отрисовки Rect."""
        rect = pg.Rect(position, (GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, self.body_color, rect)
        pg.draw.rect(screen, stroke_color, rect, width)


class Apple(GameObject):
    """Унаследованный класс объекта - 'яблоко'."""

    def __init__(self, body_color=APPLE_COLOR, position=START_POSITION,
                 occupied_cells=None):
        super().__init__(body_color, position)
        self.randomize_position(occupied_cells)

    def randomize_position(self, occupied_cells):
        """Метод, который рандомно выбирает позицию яблока."""
        while True:
            self.position = (
                randint(0, GRID_WIDTH) * GRID_SIZE,
                randint(0, GRID_HEIGHT) * GRID_SIZE
            )
            if self.position not in occupied_cells:
                break

    def draw(self):
        """Метод который отрисовывает яблоко."""
        self.rect(stroke_color=WHITE, position=self.position, width=1)


class Snake(GameObject):
    """Унаследованный класс объекта - 'змейка'."""

    def __init__(self, body_color=SNAKE_COLOR, position=START_POSITION):
        super().__init__(body_color, position)
        self.reset()

    def update_direction(self, direction):
        """Метод обновления направления после нажатия на кнопку."""
        self.direction = direction

    def move(self):
        """Метод обновляет позицию змейки."""
        head_x, head_y = self.get_head_position()

        direction_x, direction_y = self.direction

        new_x = head_x + direction_x * GRID_SIZE
        new_y = head_y + direction_y * GRID_SIZE

        new_x = new_x % SCREEN_WIDTH
        new_y = new_y % SCREEN_HEIGHT

        self.positions.insert(0, (new_x, new_y))

        self.last = self.positions.pop() if len(self.positions
                                                ) > self.length else None

    def draw(self):
        """Метод draw класса Snake."""
        self.rect(stroke_color=WHITE, position=self.get_head_position(),
                  width=1)

        if self.last:
            last_rect = pg.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pg.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def get_head_position(self):
        """Метод возвращает позицию головы змейки."""
        return self.positions[0]

    def reset(self):
        """Метод сбрасывает змейку в начальное состояние."""
        self.length = 1
        self.positions = [self.position]
        self.direction = choice([UP, DOWN, LEFT, RIGHT])

    def collision_with_oneself(self):
        """Проверяет столкновение головы с телом."""
        return self.get_head_position() in self.positions[4:]


def handle_keys(game_object):
    """Функция обработки действий пользователя."""
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            exit()
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_UP and game_object.direction != DOWN:
                game_object.update_direction(UP)
            elif event.key == pg.K_DOWN and game_object.direction != UP:
                game_object.update_direction(DOWN)
            elif event.key == pg.K_LEFT and game_object.direction != RIGHT:
                game_object.update_direction(LEFT)
            elif event.key == pg.K_RIGHT and game_object.direction != LEFT:
                game_object.update_direction(RIGHT)
            elif event.key == pg.K_ESCAPE:
                pg.quit()
                exit()


def main():
    """Основная функция main."""
    pg.init()

    snake = Snake()
    apple = Apple(occupied_cells=snake.positions)
    speed = 5

    while True:
        handle_keys(snake)
        snake.move()

        if snake.get_head_position() == apple.position:
            snake.length += 1
            if snake.length % 3 == 0:
                speed += 1
            apple.randomize_position(snake.positions)
        elif snake.collision_with_oneself():
            speed = 5
            snake.reset()
            apple.randomize_position(snake.positions)
            screen.fill(BOARD_BACKGROUND_COLOR)

        apple.draw()
        snake.draw()
        pg.display.flip()
        clock.tick(speed)


if __name__ == '__main__':
    main()
