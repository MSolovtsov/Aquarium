import random

class Fish:

    def __init__(self):
        rightFish = [
            '><>',
            '>||>',
            '>))>',
            '>||*',
            '>))*',
            r'}//>',
            '>-==>',
            '><)))>',
            '}<]]]>',
            '><xxx>',
        ]
        leftFish = [
            '<><',
            '<||<',
            '<((<',
            '*||<',
            '*((<',
            r'<\\{',
            '<==-<',
            '<(((><',
            '<[[[>{',
            '<xxx><'
        ]
        numbers = list('0123456789')  # создает список цифр от 0 до 9
        random.shuffle(numbers)  # перетасовывает их случайным образом
        idx = int(numbers[0])

        self.isRight = random.choice([True, False])
        self.fish = {
            'right' : rightFish[idx],
            'left' : leftFish[idx]
        }
        self.line = 0
        self.bufCell = 0

    '''Публичные методы класса'''
    def changeRotation(self):
        if self.isRight == True:
            self.isRight = False
        else:
            self.isRight = True

    # Сеттеры
    def setIsRight(self, isRight:bool): # задает ориентацию
        self.isRight = isRight

    def set_buffer_cell(self, cell: int): # задает буферное значение клетки положения головы в аквариуме
        self.bufCell = cell

    # Геттеры
    def getIsRight(self): # дает понимание ориентации
        return self.isRight

    def get_fish_len(self): # дает длину рыбы
        return len(self.fish['right'])

    def get_fish_view_right(self): # возврвщвет строку отображения рыбы справа
            return self.fish['right']

    def get_fish_view_left(self):  # возврвщвет строку отображения рыбы слева
            return self.fish['left']

    def get_buffer_cell(self): # возвращает буыерное значение клетки положения головы в аквариуме
        return self.bufCell
