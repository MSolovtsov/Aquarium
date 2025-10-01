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

    # Публичные методы класса
    # Сеттеры
    def setIsRight(self, isRight:bool): # задает ориентацию
        self.isRight = isRight

    def changeRotation(self):
        if self.isRight == True:
            self.isRight = False
        else:
            self.isRight = True


    # Геттеры
    def getIsRight(self): # дает понимание ориентации
        return self.isRight

    def getFishLen(self): # дает длину рыбы
        return len(self.fish['right'])

    def get_fish_view_right(self): # возврвщвет строку отображения рыбы справа
            return self.fish['right']

    def get_fish_view_left(self):  # возврвщвет строку отображения рыбы слева
            return self.fish['left']