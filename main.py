from models import Aquarium

def main():
    aqu = Aquarium(151,35)
    while True:
        aqu.clear_console()
        aqu.printAquarium()
        aqu.animation()
        # Проверка нажатия клавиши
        if input('\n\n Press Enter for movement...'): ### пока костыль
            break


if __name__ == '__main__':
    main()