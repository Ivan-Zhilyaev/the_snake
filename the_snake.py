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

BLUE_COLOR = (0, 0, 228)
RED_COLOR = (255, 0, 0)
GREEN_COLOR = (0, 255, 0)
BLACK_COLOR = (0, 0, 0)
WHITE = (255, 255, 255)
GREY = (50, 50, 50, 180)
YELLOW = (255, 255, 0)

BOARD_BACKGROUND_COLOR = BLACK_COLOR
BORDER_COLOR = WHITE
APPLE_COLOR = RED_COLOR
SNAKE_COLOR = GREEN_COLOR
STONE_COLOR = BLUE_COLOR

FPS = 5
TEXT_IDENT = 10

screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
pg.display.set_caption(
    'Игра Змейка: ENTER - старт, SPACE - пауза, ESC - выход')
clock = pg.time.Clock()


class GameObject:
    """Родительский класс объекта."""

    def __init__(self, body_color=None, position=START_POSITION):
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Метод класса который отрисовывает объект."""
        raise NotImplementedError(f'Метод "draw": {type(self).__name__}')

    def rect(self, position, outline_color=BORDER_COLOR, width=1):
        """Метод отрисовки Rect."""
        rect = pg.Rect(position, (GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, self.body_color, rect)
        pg.draw.rect(screen, outline_color, rect, width)


class Apple(GameObject):
    """Унаследованный класс объекта - 'яблоко'."""

    def __init__(self, body_color=APPLE_COLOR, position=START_POSITION,
                 occupied_cells=()):
        super().__init__(body_color, position)
        self.randomize_position(occupied_cells)

    def randomize_position(self, occupied_cells):
        """Метод, который рандомно выбирает позицию яблока."""
        while True:
            self.position = (
                randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                randint(0, GRID_HEIGHT - 1) * GRID_SIZE
            )
            if self.position not in occupied_cells:
                break

    def draw(self):
        """Метод который отрисовывает яблоко."""
        self.rect(position=self.position)


class Stone(GameObject):
    """Класс камня - препятствия."""

    def __init__(self, body_color=STONE_COLOR, occupied_cells=()):
        super().__init__(body_color)
        self.randomize_position(occupied_cells)

    def randomize_position(self, occupied_cells):
        """Рандомно выбирает позицию камня."""
        while True:
            self.position = (
                randint(0, GRID_WIDTH - 1) * GRID_SIZE,
                randint(0, GRID_HEIGHT - 1) * GRID_SIZE
            )
            if self.position not in occupied_cells:
                break

    def draw(self):
        """Отрисовывает камень."""
        self.rect(position=self.position)


class Snake(GameObject):
    """Унаследованный класс объекта - 'змейка'."""

    def __init__(self, body_color=SNAKE_COLOR, position=START_POSITION):
        super().__init__(body_color, position)
        self.reset()
        self.last = None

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

        self.last = (
            self.positions.pop()
            if len(self.positions) > self.length
            else None
        )

    def draw(self):
        """Метод draw класса Snake."""
        for i, position in enumerate(self.positions):
            if i == 0:
                self.rect(position=position, outline_color=YELLOW, width=2)
            else:
                self.rect(position=position)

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


def handle_keys(game_object, pause_game, start_game):
    """Функция обработки действий пользователя."""
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            raise SystemExit
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_UP and game_object.direction != DOWN:
                game_object.update_direction(UP)
            elif event.key == pg.K_DOWN and game_object.direction != UP:
                game_object.update_direction(DOWN)
            elif event.key == pg.K_LEFT and game_object.direction != RIGHT:
                game_object.update_direction(LEFT)
            elif event.key == pg.K_RIGHT and game_object.direction != LEFT:
                game_object.update_direction(RIGHT)
            elif event.key == pg.K_RETURN and start_game:
                pause_game = not pause_game
                start_game = False
            elif event.key == pg.K_SPACE and not start_game:
                pause_game = not pause_game
            elif event.key == pg.K_ESCAPE:
                pg.quit()
                raise SystemExit
    return pause_game, start_game


def start_pause_menu(printable_text='СТАРТ', font_size=36, color=GREEN_COLOR):
    """Отрисовывает меню паузы."""
    font = pg.font.Font(None, font_size)
    text = font.render(printable_text, True, color)
    text_rect = text.get_rect(center=START_POSITION)
    text_bg = pg.Rect(
        SCREEN_WIDTH // 2 - text.get_width() // 2 - 5,
        SCREEN_HEIGHT // 2 - text.get_height() // 2 - 5,
        text.get_width() + 10,
        text.get_height() + 10
    )
    pg.draw.rect(screen, GREY, text_bg)
    screen.blit(text, text_rect)


def draw_menu(score, record_score, speed_snake):
    """Отрисовывает счет."""
    font = pg.font.Font(None, 24)
    text_score = font.render(f'Счет: {score}', True, YELLOW)
    screen.blit(text_score, (TEXT_IDENT, TEXT_IDENT))

    text_best_score = font.render(
        f'Рекорд: {max(record_score) if record_score else 0}', True, YELLOW
    )
    screen.blit(
        text_best_score,
        (SCREEN_WIDTH - TEXT_IDENT - text_best_score.get_width(), TEXT_IDENT)
    )

    text_speed = font.render(f'Скорость: {speed_snake}', True, YELLOW)
    screen.blit(
        text_speed,
        (SCREEN_WIDTH // 2 - text_speed.get_width() // 2, TEXT_IDENT)
    )


def checking_coordinates(object_snake, stones, object_apple):
    """Создает список занятых координат и отправляет его в метод яблока."""
    occupied_cells = object_snake.positions + [
        stone.position for stone in stones
    ]
    object_apple.randomize_position(occupied_cells)


def change_menu_data(
        fps, score, record_score, speed_snake,
        object, reset=False):
    """Изменяет данные программы в зависимости от сценария столкновения."""
    if reset:
        score = 0
        fps = FPS
        speed_snake = 1
        object.reset()
    else:
        object.length += 1
        score += 1
        if object.length % 3 == 0:
            fps += 1
            speed_snake += 1
    record_score.append(score)
    return fps, score, record_score, speed_snake


def main():
    """Основная функция main."""
    pg.init()

    snake = Snake()
    apple = Apple(occupied_cells=snake.positions)

    stones = []
    occupied_cells = snake.positions + [apple.position]
    for _ in range(3):
        stone = Stone(occupied_cells=occupied_cells)
        stones.append(stone)
        occupied_cells.append(stone.position)

    fps = FPS
    score = 0
    record_score = []
    speed_snake = 1
    pause_game = True
    start_game = True

    while True:
        pause_game, start_game = handle_keys(snake, pause_game, start_game)
        screen.fill(BOARD_BACKGROUND_COLOR)

        if pause_game:
            apple.draw()
            snake.draw()
            for stone in stones:
                stone.draw()
            draw_menu(score, record_score, speed_snake)
            if start_game:
                start_pause_menu()
            else:
                start_pause_menu(
                    printable_text='ПАУЗА',
                    font_size=36,
                    color=RED_COLOR
                )

        else:
            snake.move()
            if snake.get_head_position() == apple.position:
                fps, score, record_score, speed_snake = change_menu_data(
                    fps, score, record_score, speed_snake,
                    snake, reset=False)
                checking_coordinates(snake, stones, apple)

            elif snake.collision_with_oneself():
                fps, score, record_score, speed_snake = change_menu_data(
                    fps, score, record_score, speed_snake,
                    snake, reset=True)
                checking_coordinates(snake, stones, apple)

            for stone in stones:
                if snake.get_head_position() == stone.position:
                    fps, score, record_score, speed_snake = change_menu_data(
                        fps, score, record_score, speed_snake,
                        snake, reset=True)
                    checking_coordinates(snake, stones, apple)
                    break

            apple.draw()
            snake.draw()
            stone.draw()
            for stone in stones:
                stone.draw()
            draw_menu(score, record_score, speed_snake)

        pg.display.flip()
        clock.tick(fps)


if __name__ == '__main__':
    main()
