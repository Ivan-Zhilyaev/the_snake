from random import choice, randint

import pygame as pg

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвета
BOARD_BACKGROUND_COLOR = (0, 0, 0)
BLUE_COLOR = (93, 216, 228)
RED_COLOR = (255, 0, 0)
GREEN_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 10

# Настройка игрового окна:
screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
pg.display.set_caption('Змейка')
clock = pg.time.Clock()


class GameObject:
    """Родительский класс объекта."""

    def __init__(self, body_color=None,
                 position=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)):
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Метод класса который отрисовывает объект."""
        raise NotImplementedError(f'Метод "draw": {type(self).__name__}')

    def rect(self, color, position, width=None):
        """Метод отрисовки Rect."""
        rect = pg.Rect(position, (GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, self.body_color, rect)
        pg.draw.rect(screen, color, rect, width)


class Apple(GameObject):
    """Унаследованный класс объекта - 'яблоко'."""

    def __init__(self, body_color=RED_COLOR,
                 position=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)):
        super().__init__(body_color, position)
        self.randomize_position(position)

    def randomize_position(self, snake_positions):
        """Метод, который рандомно выбирает позицию яблока."""
        while True:
            self.position = (
                randint(0, GRID_WIDTH) * GRID_SIZE,
                randint(0, GRID_HEIGHT) * GRID_SIZE
            )
            if self.position not in snake_positions:
                break

    def draw(self):
        """Метод который отрисовывает яблоко."""
        self.rect(BLUE_COLOR, position=self.position, width=1)


class Snake(GameObject):
    """Унаследованный класс объекта - 'змейка'."""

    def __init__(self, body_color=GREEN_COLOR,
                 position=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)):
        super().__init__(body_color, position)
        self.body_color = body_color
        self.reset()

    def update_direction(self, direction):
        """Метод обновления направления после нажатия на кнопку."""
        self.direction = direction

    def move(self):
        """Метод обновляет позицию змейки."""
        # Получение текущей головной позиции.
        head_x, head_y = self.get_head_position()

        direction_x, direction_y = self.direction

        new_x = head_x + direction_x * GRID_SIZE
        new_y = head_y + direction_y * GRID_SIZE

        new_x = new_x % SCREEN_WIDTH
        new_y = new_y % SCREEN_HEIGHT

        # Обновление списка позиций.
        self.positions.insert(0, (new_x, new_y))

        self.last = self.positions.pop(-1) if len(self.positions
                                                  ) > self.length else None

    def draw(self):
        """Метод draw класса Snake."""
        self.rect(BLUE_COLOR, position=self.get_head_position(), width=1)

        if self.last:
            last_rect = pg.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pg.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

    def get_head_position(self):
        """Метод возвращает позицию головы змейки."""
        return self.positions[0]

    def reset(self):
        """Метод сбрасывает змейку в начальное состояние."""
        self.length = 1
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = choice([UP, DOWN, LEFT, RIGHT])

    def collision_with_oneself(self):
        """Проверяет столкновение головы с телом."""
        return self.positions[0] in self.positions[4:]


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
    apple = Apple(position=snake.positions)

    while True:
        # Обработка нажатий клавиатуры и мыши.
        handle_keys(snake)
        # Обновляем позицию змейки.
        snake.move()

        # Если змейка съела яблоко.
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position(snake.positions)
        # Если змейка укусила сама себя.
        if snake.collision_with_oneself():
            snake.reset()
            apple.randomize_position(snake.positions)
            screen.fill(BOARD_BACKGROUND_COLOR)

        # Рисуем объекты.
        apple.draw()
        snake.draw()
        pg.display.update()
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
