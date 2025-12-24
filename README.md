# Игра: the_snake!

# Вариант: оставить все камни.
# occupied_cells = snake.positions + [s.position for s in stones]
# Яблоко не появится ни на змейке, ни на любом из камней

# Вариант: удаляем камень из списка.
# stones = [s for s in stones if s != stone]
# Либо так удаляем:
# stones.remove(stone)
# Теперь occupied_cells не включает этот камень
# occupied_cells = snake.positions + [s.position for s in stones]

# Вариант: перемещаем все камни.
# for s in stones:
#    s.randomize_position(snake.positions + [apple.position])
# Теперь учитываем новые позиции
# occupied_cells = snake.positions + [s.position for s in stones]

# Удаляем старый камень через цикл for i, stone in enumerate(stones):
# removed_stone = stones.pop(i)
# Создаем новый камень в случайном месте
# occupied_cells = snake.positions + [apple.position] + [s.position for s in stones]
# new_stone = Stone(occupied_cells=occupied_cells)
# stones.append(new_stone)
# Перемещаем яблоко
# occupied_cells = snake.positions + [s.position for s in stones]
# apple.randomize_position(occupied_cells)