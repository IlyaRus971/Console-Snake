import keyboard
import sys
import time
import random
import os

meow = "\033[32m"
meow2 = "\033[31m"
#Игра 
def game_zm(meow):
    print("Выберите размеры поля. Рекомендация 30 x 10")
    x = int(input("x (по строке):"))
    y = int(input("y (по столбцу):"))
    # змея
    snake = [(0, 0)]
    bread_x, bread_y = snake[0]
    # еда
    apple = [(0, 0)]
    apple_x, apple_y = apple[0]

    sys.stdout.write("\033[?25l\033[2J")

    RESET = "\033[0m"
    flagGOsnake = 0 #флаг хода 
    applelog = 0 #очки
    flag_wh = 0 #флаг укуса хвоста

    #задаем рандом для еды
    apple_x = random.randint(0, x-1)
    apple_y = random.randint(0, y - 1)

    while True:
        sys.stdout.write("\033[H")  # вернуть курсор в левый верхний угол
        if keyboard.is_pressed("w"):
            bread_y -= 1
            flagGOsnake = 1
        elif keyboard.is_pressed("s"):
            bread_y += 1
            flagGOsnake = 2
        elif keyboard.is_pressed("a"):
            bread_x -= 1
            flagGOsnake = 3
        elif keyboard.is_pressed("d"):    
            bread_x += 1
            flagGOsnake = 4
        elif keyboard.is_pressed("esc"):
            break

        #контроль рамок
        if bread_x < 0: bread_x = 0
        if bread_x >= x: bread_x = x - 1
        if bread_y < 0: bread_y = 0
        if bread_y >= y: bread_y = y - 1

        #Сметрь змейки от хвоста
        core = len(snake[0:])
        if core > 1:
            for seg_x, seg_y in snake[1:]:
                if (seg_x, seg_y) == snake[0]:
                    flag_wh += 1
                    break
        if flag_wh == 1:
            break

        #питание змейки
        snake.insert(0, (bread_x, bread_y))
        if (apple_x, apple_y) == (bread_x, bread_y):
            applelog += 1
            apple_x = random.randint(0, x - 1)
            apple_y = random.randint(0, y - 1)
        else:
            snake.pop()

        #отрисовка поля 
        for y_1 in range(y):
            for x_1 in range(x):
                if (x_1, y_1) == snake[0]:
                    sys.stdout.write(meow + "@" + RESET)
                elif (x_1, y_1) in snake:
                    sys.stdout.write(meow + "#" + RESET)
                elif x_1 == apple_x and y_1 == apple_y:
                    sys.stdout.write(meow2 + "o" + RESET)
                else:
                    sys.stdout.write(".")
            sys.stdout.write("\n")
        print("съедено яблок:", applelog)
        
                #движение
        if flagGOsnake == 1:
            bread_y -= 1
        elif flagGOsnake == 2:
            bread_y += 1
        elif flagGOsnake == 3:
            bread_x -= 1
        elif flagGOsnake == 4:
            bread_x += 1

        sys.stdout.flush()
        time.sleep(0.1)
    return flag_wh == 1

def color(n):
    # RED = 1, GREEN = 2, YELLOW = 3, BLUE = 4, MAGENTA = 5, CYAN = 6, WHITE = 7
    colors = {
        1: "\033[31m", 2: "\033[32m", 3: "\033[33m", 4: "\033[34m", 5: "\033[35m",
        6: "\033[36m", 7: "\033[37m"
    }
    return colors.get(n, "\033[32m")

def main_menu():
    global meow
    while True:
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()
        print("░░███████╗░███╗░░██╗░█████╗░░░██╗░░██╗░███████╗\n░░██╔════╝░████╗░██║░██╔══██╗░██║░██╔╝░██╔════╝\n░░███████╗░██╔██╗██║░███████║░█████═╝░░█████╗░░\n░░╚════██║░██║╚████║░██╔══██║░██╔═██╗░░██╔══╝░░\n░░███████║░██║░╚███║░██║░░██║░██║░╚██╗░███████╗\n░░╚══════╝░╚═╝░░╚══╝░╚═╝░░╚═╝░╚═╝░░╚═╝░╚══════╝\n░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░by.Meowthon")
        print()
        print("1. Играть\n2. Настройки")
        try:
            num = int(input("Введите номер выбранной функции:"))
        except ValueError:
            print("Введите 1 или 2")
            time.sleep(4.0)
            continue 
        if num == 1:
            flag_wh = game_zm(meow)
            if flag_wh == 1:
                print("Змейка умерла откусив свой хвост :(")
                input("Нажмите Enter...")
                continue
        elif num == 2:
            print("1. RED\n2. GREEN\n3. YELLOW\n4. BLUE\n5. MAGENTA\n6. CYAN\n7. WHITE")
            n = int(input("Введите число цвета:"))
            meow = color(n)
            continue

if __name__ == "__main__": 
    main_menu()