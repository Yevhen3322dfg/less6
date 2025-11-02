
#try:
    #print("Division by zero:")
#except (ZeroDivisionError, NameError) as error:
    #print(error.__str__)
    #print('Це помилка або ділення на 0, або назви!')
#else:
   # print("Без посилка")
#finally:
    #print("Кінець конструкції")

#class MyException(BaseException):
   # def __str__(self):
        #return "Custom Exception Error"


#print('Raise error:')
#raise MyException

#class Rustgame(BaseException)
    #def __str__(self):
        #return "Timed Out"





import warnings


try:
    print("Виконалось")
except:
    print('Не виконалось')
else:
    print("Без помилок")
finally:
    print("Кінець конструкції")


class MyException(BaseException):
    def __str__(self):
        return"Custom Exctption Error"


print("Warning:")

class MyWarning(Warning):
    def __str__(self):
        return "My Warning"

warnings.simplefilter("once", MyWarning)

warnings.warn('Тут може бути помилка\/', MyWarning)
warnings.warn('Тут може бути помилка\/', MyWarning)
warnings.warn('Тут може бути помилка\/', Warning)
warnings.warn('Тут може бути помилка\/',Warning)

a = input()

if a=="1231":
    pass
elif a=="qweqwe":
    pass

