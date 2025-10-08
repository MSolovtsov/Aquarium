import os
import platform
import random
from .fish import Fish
from .seaweed import Seaweed


class Aquarium:

    def __init__(self, width: int, height: int):
        # Заполняем аквариум
        self.width = width
        self.height = height
        self.aquarium = [[0 for _ in range(self.width)] for _ in range(self.height)]
        self.__generate_aquarium()

        # Рассеиваем растительность
        self.seaweedMap = {}
        self.__seaweed_plant()

        # Заселяем рыб
        self.fishMap = {}  # dict[int, Fish]
        self.__fish_settlement()

    '''Публичные методы класса'''
    def printAquarium(self):  # отображаем аквариум
        for i in range(self.height):
            position = self.__find_horizontal_position(i)
            if position != 0:
                self.__fill_fish_line(i, position)
            else:
                self.__fill_empty_line(i, 0, self.width)

            print()

    def animation(self): # анимация движения рыб
        # изменяем только те строки, где есть рыбы
        for i in self.fishMap.keys():
            fish = self.fishMap[i]
            point = self.__find_horizontal_position(i)

            if not self.__fish_space(fish, i, point):
                self.fishMap[i].changeRotation()

            self.aquarium[i][point] = fish.get_buffer_cell()
            if fish.getIsRight():
                self.fishMap[i].set_buffer_cell(self.aquarium[i][point + 1])
                self.aquarium[i][point + 1] = 1
            else:
                self.fishMap[i].set_buffer_cell(self.aquarium[i][point - 1])
                self.aquarium[i][point - 1] = 1

    def clear_console(self):
        command = 'cls' if platform.system().lower() == 'windows' else 'clear'
        os.system(command)


    '''Приватные методы класса'''
    def __generate_aquarium(self):  # заполняем границу аквариума
        for i in range(self.height):
            for j in range(self.width):
                if j == 0 or j == self.width - 1 or (i == self.height - 1 and j % 2 == 0):
                    self.aquarium[i][j] -= 1
                elif (i == self.height - 2 and j % 2 != 0) or (i == self.height - 3 and j % 2 == 0):
                    self.aquarium[i][j] += 2

    def __fill_empty_line(self, line: int, start_position: int, end_positon: int):  # заполняет линию без рыб
        for i in range(start_position, end_positon):
            match self.aquarium[line][i]:
                case -2:
                    divisors = list('123')
                    random.shuffle(divisors)  # перетасовывает их случайным образом
                    div = int(divisors[0])
                    if div % 3 == 0:
                        print(')', end='')
                    else:
                        print('(', end='')
                case -1:
                    print(' ', end='')
                case 0:
                    print(' ', end='')
                case 2:
                    print(';', end='')
                case _:
                    print('?', end='')

    '''Рыбные методы'''
    def __fish_settlement(self):  # заселяем рыбок
        numbers = list('456789')  # создает список цифр от 4 до 9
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
        for i in range(fish.get_fish_len()):
            if self.aquarium[height][width - i] == -1 or self.aquarium[height][width + i] == -1:
                return False
        return True

    def __fish_line(self, line: int):  # есть ли рыба на той же линии
        if line in self.fishMap.keys():
                return False
        return True

    def __find_horizontal_position(self, line: int):
        for j in range(self.width):
            if self.aquarium[line][j] == 1:
                position = j
                return position
        return 0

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

    '''Водорослевые методы'''
    def __seaweed_plant(self): # засеивает ростительность
        numbers = list('234')  # создает список цифр от 2 до 4
        random.shuffle(numbers)  # перетасовывает их случайным образом
        num_of_seaweed = int(numbers[0])
        for i in range(num_of_seaweed):
            seaweed = Seaweed(self.height)
            position = self.__seaweed_line()
            self.seaweedMap.update({position: seaweed})
            self.__fill_seaweed(position, seaweed)

    def __seaweed_line(self): # возвращает точку на горизоне
        while True:
            seaweed_width = random.randrange(1, self.width)
            if seaweed_width in self.seaweedMap.keys():
                continue
            break
        return seaweed_width

    def __fill_seaweed(self, line: int, seaweed: Seaweed):
        for i in range(seaweed.get_levels()[0], seaweed.get_levels()[len(seaweed.get_levels()) - 1]):
            self.aquarium[i][line] -= 2


