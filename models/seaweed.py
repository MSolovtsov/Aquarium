import random

class Seaweed():

    def __init__(self, aqu_high: int):
        divisors= list('234')
        random.shuffle(divisors)  # перетасовывает их случайным образом
        div = int(divisors[0])
        self.high = int(aqu_high / div)
        self.levels = []
        for i in range(self.high):
            buf_high = aqu_high - (self.high + 2) + i
            self.levels.append(buf_high)

    '''Публичные методы'''
    # Геттеры
    def get_levels(self): # координаты height
        return self.levels


