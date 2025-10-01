import os
import platform
import random
from .fish import Fish


class Aquarium:

    def __init__(self, width: int, height: int):
        # Заполняем аквариум
        self.width = width
        self.height = height
        self.aquarium = [[0 for _ in range(self.width)] for _ in range(self.height)]
        self.__generate_aquarium()

        # Заселяем рыб
        self.fishMap = {}  #dict[int, Fish]
        self.__fish_settlement()

    # Публичные методы класса
    def printAquarium(self):  # отображаем аквариум
        for i in range(self.height):
            position = self.__find_horizontal_position(i)
            if position != 0:
                self.__fill_fish_line(i, position)
            else:
                self.__fill_empty_line(i, 0, self.width)

            print()

    def animation(self):
        for i in self.fishMap.keys():
            fish = self.fishMap[i]
            point = self.__find_horizontal_position(i)

            if not self.__fish_space(fish, i, point):
                self.fishMap[i].changeRotation()

            self.aquarium[i][point] = 0
            if fish.getIsRight():
                self.aquarium[i][point + 1] = 1
            else:
                self.aquarium[i][point - 1] = 1

    def clear_console(self):
        command = 'cls' if platform.system().lower() == 'windows' else 'clear'
        os.system(command)

    # Приватные методы класса
    def __generate_aquarium(self):  # заполняем границу аквариума
        for i in range(self.height):
            for j in range(self.width):
                if j == 0 or j == self.width - 1 or (i == self.height - 1 and j % 2 == 0):
                    self.aquarium[i][j] -= 1
                elif i == 0 and j % 2 == 0:
                    self.aquarium[i][j] -= 2
                elif (i == self.height - 2 and j % 2 != 0) or (i == self.height - 3 and j % 2 == 0):
                    self.aquarium[i][j] -= 3


    def __fish_settlement(self):  # заселяем рыбок
        numbers = list('456789')  # создает список цифр от 0 до 9
        random.shuffle(numbers)  # перетасовывает их случайным образом
        num_of_fish = int(numbers[0])
        for i in range(num_of_fish):
            fish = Fish()
            self.__fish_generate(fish)

    def __fish_generate(self, fish: Fish):  # ставим рыбу на конкретное место
        while True:
            fish_height = random.randrange(3, self.height - 3)  # от 3 до hight-3
            fish_width = random.randrange(0, self.width)
            if (self.__fish_space(fish, fish_height, fish_width) and
                    self.__fish_line(fish_height)):
                self.aquarium[fish_height][fish_width] += 1
                self.fishMap.update({fish_height: fish})
                break

    def __fish_space(self, fish: Fish, height: int, width: int):
        # есть ли пространство отрисовать рыбу
        for i in range(fish.getFishLen()):
            if self.aquarium[height][width - i] == -1 or self.aquarium[height][width + i] == -1:
                return False
        return True

    def __fish_line(self, line: int):  # есть ли рыба на той же линии
        for i in range(len(self.aquarium[line])):
            if self.aquarium[line][i] == 1:
                return False
        return True

    def __find_horizontal_position(self, line: int):
        for j in range(self.width):
            if self.aquarium[line][j] == 1:
                position = j
                return position
        return 0

    def __fill_empty_line(self, line: int, start_position: int, end_positon: int):  # заполняет линию без рыб
        for i in range(start_position, end_positon):
            match self.aquarium[line][i]:
                case -3:
                    print(';', end='')
                case -2:
                    print('_', end='')
                case -1:
                    print('#', end='')
                case 0:
                    print(' ', end='')
                case _:
                    print('?', end='')

    def __fill_fish_line(self, line: int, head_positon: int):  # запоняет линию с рыбой (узнает какая рыба)

        line_int = int(line)
        fish = self.fishMap[line_int]

        if fish.getIsRight():
            tail_position = head_positon - len(fish.get_fish_view_right()) + 1
            self.__fill_empty_line(line, 0, tail_position)
            for i in range(len(fish.get_fish_view_right())):
                print(fish.get_fish_view_right()[i], end='')
            self.__fill_empty_line(line, head_positon + 1, self.width)

        else:
            self.__fill_empty_line(line, 0, head_positon)
            fish_length = len(fish.get_fish_view_left())
            for i in range(fish_length):
                print(fish.get_fish_view_left()[i], end='')
            self.__fill_empty_line(line, head_positon + fish_length, self.width)
