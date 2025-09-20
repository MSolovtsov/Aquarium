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
            r'<\\<',
            '<==-<',
            '<(((><',
            '<[[[>{',
            '<xxx><'
        ]
        numbers = list('0123456789')  # создает список цифр от 0 до 9
        random.shuffle(numbers)  # перетасовывает их случайным образом
        idx = int(numbers[0])

        self.isRight = False
        self.fish = {
            'right' : rightFish[idx],
            'left' : leftFish[idx]
        }

    # Публичные методы класса
    def printFish(self): # возврвщвет строку отображения рыбы
        if self.isRight:
            return self.fish['right']
        else:
            return self.fish['left']

    # Сеттеры
    def setOrientation(self, isRight:bool): # задает ориентацию
        self.isRight = isRight

    # Геттеры
    def getOrientation(self): # дает понимание ориентации
        return self.isRight

    def getFishLen(self): # дает длину рыбы
        return len(self.fish['right'])