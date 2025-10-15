import sys, math
import mathplotlib as plt
import numpy as np

RED='\u001b[41m'
GREEN='\u001b[48;5;64m'
END = '\u001b[0m'
YELLOW='\u001b[48;5;220m'
'''
def task1():
    line =' '*4
    lenght=15
    hight=12
    i=0
    for i in range(1,hight+1):
        if 1<=i<=(hight/3):
            print(f'{YELLOW}{line * lenght}{END}')
            i+=1
        elif (hight/3 +1)<=i<=(hight/3 *2):
            print(f'{GREEN}{line * lenght}{END}')
            i+=1
        elif (hight/4 *3)<=i<=(hight+1):
            print(f'{RED}{line * lenght}{END}')
            i+=1
print(task1())

def task4():
    file = open('sequence.txt')
    element = [float(x) for x in file]
    i = 0
    line=' '
    sum_chet = 0
    sum_nechet = 0
    for i in range(len(element)):
        if i % 2 == 0:
            sum_chet += (element[i])
        else:
            sum_nechet += (element[i])

    medium_chet = abs(sum_chet / 125)
    medium_nechet = abs(sum_nechet / 125)
    necet_percent=int((medium_nechet*100)//(medium_nechet+medium_chet))
    chet_percent=100-necet_percent
    print(necet_percent,chet_percent)
    print(f'{RED}{'Нечетные, 32%'}{line * necet_percent}{END}')
    print(f'{GREEN}{'Четные, 68%'}{line * chet_percent}{END}')
print(task4())

def task3():
    dial_length = 10
    label = "График функции y=|x|"
    print(label)
    for i in range(9,-1,-1):
        print(i, '-'*i,'*','-'*(12-i))
    print('  ','0')

print(task3())'''
ESC = "\x1b"
CSI = f"{ESC}["
RESET = f"{CSI}0m"
END = '\u001b[0m'


def task2(width=40):
    i=5

    print((f"{CSI}48;5;15m{' ' * width}{RESET}{END}")*i)
    print((f"{CSI}48;5;16m{' ' * 8}{RESET}{CSI}48;5;15m{' ' * 24}{CSI}48;5;16m{' ' * 8}{END}")*i)
    print(
        (f"{CSI}48;5;15m{' ' * 6}{CSI}48;5;16m{' ' * 7}{RESET}{CSI}48;5;15m{' ' * 14}{CSI}48;5;16m{' ' * 7}{CSI}48;5;15m{' ' * 6}{END}")*i)
    print(
        (f"{CSI}48;5;15m{' ' * 9}{CSI}48;5;16m{' ' * 6}{RESET}{CSI}48;5;15m{' ' * 10}{CSI}48;5;16m{' ' * 6}{CSI}48;5;15m{' ' * 9}{END}")*i)
    print(
        (f"{CSI}48;5;15m{' ' * 12}{CSI}48;5;16m{' ' * 5}{RESET}{CSI}48;5;15m{' ' * 6}{CSI}48;5;16m{' ' * 5}{CSI}48;5;15m{' ' * 12}{END}")*i)
    print(
        (f"{CSI}48;5;15m{' ' * 15}{CSI}48;5;16m{' ' * 4}{RESET}{CSI}48;5;15m{' ' * 2}{CSI}48;5;16m{' ' * 4}{CSI}48;5;15m{' ' * 15}{END}")*i)

    print(
        (f"{CSI}48;5;15m{' ' * 18}{CSI}48;5;16m{' ' * 2}{RESET}{CSI}48;5;15m{' ' * 0}{CSI}48;5;16m{' ' * 2}{CSI}48;5;15m{' ' * 18}{END}")*i)
    print(
        (
            f"{CSI}48;5;15m{' ' * 18}{CSI}48;5;16m{' ' * 2}{RESET}{CSI}48;5;15m{' ' * 0}{CSI}48;5;16m{' ' * 2}{CSI}48;5;15m{' ' * 18}{END}")*i)
    print(
        (
            f"{CSI}48;5;15m{' ' * 18}{CSI}48;5;16m{' ' * 2}{RESET}{CSI}48;5;15m{' ' * 0}{CSI}48;5;16m{' ' * 2}{CSI}48;5;15m{' ' * 18}{END}")*i)

print(task2())




































