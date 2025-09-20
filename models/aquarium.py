import random
from .fish import  Fish

class Aquarium:
    def __init__(self, width: int, height: int):
        # Заполняем аквариум
        self.width = width
        self.height = height
        self.aquarium = [[0 for _ in range(self.width)] for _ in range(self.height)]
        self.__generate_aquarium()

        # Заселяем рыб
        self.fish = []
        self.__fish_settlement()

    # Публичные методы класса
    def printAquarium(self): # отображаем аквариум
        for i in range(self.height):
            for j in range(self.width):
                match self.aquarium[i][j]:
                    case 0:
                        print(' ', end=' ')
                    case -1:
                        print('#', end=' ')
                    case 1:
                        print(self.aquarium[i][j], end=' ')
                    case _:
                        print('?', end=' ')
            print()

    # Приватные методы класса
    def __generate_aquarium(self): # заполняем границу аквариума
        for i in range(self.height):
            for j in range(self.width):
                if j == 0 or j == self.width - 1 or i == self.height - 1:
                    self.aquarium[i][j] -= 1


    def __fish_settlement(self): # заселяем рыбок
        numbers = list('456789')  # создает список цифр от 0 до 9
        random.shuffle(numbers)  # перетасовывает их случайным образом
        num_of_fish = int(numbers[0])
        for i in range(num_of_fish):
            self.fish.append(Fish())
            self.__fish_generate(self.fish[len(self.fish)-1])


    def __fish_generate(self, fish: Fish):
        while True:
            fish_height = random.randrange(3, self.height)  # от 2 до hight-1
            fish_width = random.randrange(1, self.width)
            if self.__fish_space(fish, fish_height, fish_width):
                self.aquarium[fish_height][fish_width] = 1
                break


    def __fish_space(self, fish: Fish, height: int, width: int):
        if fish.getIsRight():
            for i in range(fish.getFishLen()):
                if self.aquarium[height][width-i] != 0:
                    return False
        else:
            for i in range(fish.getFishLen()):
                if self.aquarium[height][width+i] != 0:
                    return False
        return True
