
#Значения нессылочных переменных передаются по значеннию
def Fun1(x, y):
        x = 1
        y = 3

#Значения ссылочных переменных передаются по ссылке
def Fun2(z):
        z[0] = 1
        z[1] = 2

#Возвращаемое значение
def Fun3(x, y):
        z = x + y
        return z

#Необязательные параметры
def Fun4(name = 'Tom'):
        print('Имя клиента', name)

#Именованные параметры
def Fun5(name, age):
        print('Имя клиента ', name, 'его возраст: ', age)

#Неопределённое количество параметров
def Fun6(*params):
        for item in params:
                print(item, end=';')
        print()

def Main():
        a = 5
        b = 7
        Fun1(a, b)
        print('Fun1: ', a, b)

        c = [7, 8]
        Fun2(c)
        print('Fun2 ', c)

        m = Fun3(a, b)
        print('Fun3: ', m)

        Fun4()
        Fun4('Bob')

        Fun5('Piter', 25)
        Fun5(age=25, name='Piter')

        Fun6('p1', 'p2', 'p3')
        Fun6('p1', 'p2', 'p3', 'p5')


if __name__ == '__main__':
        Main()

#sum = lambda a, b: a + b
 
#print(sum(4, 5))    # 9
#print(sum(5, 6))    # 11

#def srt(x):
#    return x[1]

#a = [(5, 9), (1, 3), (15, 2), (2, 5)]

#print('a= ', a)
#a.sort(key=lambda x: x[1])
#print('Отсортированный массив: ', a)
