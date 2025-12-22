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
BLACK_COLOR = (0, 0, 0)
BLUE_COLOR = (93, 216, 228)
RED_COLOR = (255, 0, 0)
GREEN_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 5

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

    def __init__(self, body_color=RED_COLOR, position=[]):
        super().__init__(body_color, position)
        self.randomize_position(position)

    def randomize_position(self, snake_positions):
        """Метод, который рандомно выбирает позицию яблока."""
        while True:
            self.position = (
                randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                randint(0, GRID_HEIGHT - 1) * GRID_SIZE
            )
            if self.position not in snake_positions:
                break

    def draw(self):
        """Метод который отрисовывает яблоко."""
        self.rect(BLUE_COLOR, position=self.position, width=1)


class Snake(GameObject):
    """Унаследованный класс объекта - 'змейка'."""

    def __init__(self, body_color=GREEN_COLOR,
                 positions=[(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]):
        super().__init__(body_color, positions)
        self.body_color = body_color
        self.positions = positions
        self.length = 1
        self.direction = RIGHT
        self.next_direction = None

    def update_direction(self):
        """Метод обновления направления после нажатия на кнопку."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Метод обновляет позицию змейки."""
        # Получение текущей головной позиции.
        self.d_x, self.d_y = self.get_head_position()

        self.d_x += GRID_SIZE * self.direction[0]
        self.d_y += GRID_SIZE * self.direction[1]

        if self.direction[0] == 1 and self.d_x + GRID_SIZE > SCREEN_WIDTH:
            self.d_x = 0
        elif self.direction[0] == -1 and self.d_x < 0:
            self.d_x = SCREEN_WIDTH - GRID_SIZE

        if self.direction[1] == 1 and self.d_y + GRID_SIZE > SCREEN_HEIGHT:
            self.d_y = 0
        elif self.direction[1] == -1 and self.d_y < 0:
            self.d_y = SCREEN_HEIGHT - GRID_SIZE

        # Обновление списка позиций.
        self.positions.insert(0, (self.d_x, self.d_y))

        if len(self.positions) > self.length:
            self.last = self.positions[-1]
            self.positions.pop()
        else:
            self.last = None

    def draw(self):
        """Метод draw класса Snake."""
        for position in self.positions[:-1]:
            self.rect(BLUE_COLOR, position, 1)

        self.rect(BLUE_COLOR, position=self.positions[0], width=1)

        if self.last:
            last_rect = pg.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pg.draw.rect(screen, BLACK_COLOR, last_rect)

    def get_head_position(self):
        """Метод возвращает позицию головы змейки."""
        return self.positions[0]

    def reset(self):
        """Метод сбрасывает змейку в начальное состояние."""
        self.length = 1
        self.positions.clear()
        self.positions = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = choice([UP, DOWN, LEFT, RIGHT])

    def check_collision_with_self(self):
        """Проверяет столкновение головы с телом."""
        return self.positions[0] in self.positions[1:]


def handle_keys(game_object):
    """Функция обработки действий пользователя."""
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            raise SystemExit
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pg.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pg.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pg.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """Основная функция main."""
    pg.init()

    snake = Snake()
    apple = Apple(position=snake.positions)

    running = True
    while running:
        # Обработка нажатий клавиатуры и мыши.
        handle_keys(snake)
        # Обновляем направление движения змейки.
        snake.update_direction()
        # Делаем фон черным.
        screen.fill(BLACK_COLOR)
        # Обновляем позицию змейки.
        snake.move()

        # Если змейка съела яблоко.
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position(snake.positions)
        # Если змейка укусила сама себя.
        if snake.check_collision_with_self():
            snake.reset()
            apple.randomize_position(snake.positions)

        # Рисуем объекты.
        apple.draw()
        snake.draw()
        pg.display.update()
        clock.tick(SPEED)


if __name__ == '__main__':
    main()
