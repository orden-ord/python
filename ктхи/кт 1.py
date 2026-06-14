import math


def run_test():

  print("вопрос 1: 2 + 2 * 2 = ?")
  print("1) 8")
  print("2) 6")
  print("3) 4")
  answer1 = input("введите номер ответа: ")
  if answer1 == "2":
    print("правильно")
  else:
    print("не правильно")
  print()


  print("вопрос 2: столица италии?")
  print("1) рим")
  print("2) мадрид")
  print("3) париж")
  answer2 = input("введите номер ответа: ")
  if answer2 == "1":
    print("правильно")
  else:
    print("не правильно")
  print()

  print("вопрос 3: какой язык мы сейчас учим?")
  print("1) c++")
  print("2) java")
  print("3) python")
  answer3 = input("введите номер ответа: ")
  if answer3 == "3":
    print("правильно")
  else:
    print("не правильно")


def solve_quadratic_equation():
  print("введите коэффициенты для уравнения ax^2 + bx + c = 0")
  a = float(input("введите a: "))
  b = float(input("введите b: "))
  c = float(input("введите c: "))

 
  discriminant = (b**2) - (4 * a * c)

  if discriminant > 0:
   
    x1 = (-b + math.sqrt(discriminant)) / (2 * a)
    x2 = (-b - math.sqrt(discriminant)) / (2 * a)
    print(f"корни: x1 = {x1}, x2 = {x2}")
  elif discriminant == 0:
    
    x = -b / (2 * a)
    print(f"корень: x = {x}")
  else:

    print("уравнение не имеет действительных корней.")


def calculate_average_of_evens():
  print("вводите числа. для завершения введите 100.")

  sum_of_evens = 0
  count_of_evens = 0
  current_number = int(input())


  while current_number != 100:
  
    if current_number % 2 == 0:
      sum_of_evens += current_number
      count_of_evens += 1
    current_number = int(input())

  
  if 100 % 2 == 0:
      sum_of_evens += 100
      count_of_evens += 1


  if count_of_evens > 0:
    average = sum_of_evens / count_of_evens
    print(f"среднее арифметическое четных чисел: {average}")
  else:
    print("четных чисел не было.")


def check_first_letter():
  print("введите предложение:")
  text = input()
  

  result = "YES"

  text = " " + text
  

  i = 1

  while i < len(text):

    if text[i-1] == ' ':
  
      first_letter = text[i].upper()
  
      if first_letter not in ('A', 'B', 'C'):
        result = "NO"
     
        break
    i += 1
    
  print(result)



print("введите номер задания (1, 2, 3 или 4):")
task_number = input()

if task_number == "1":
  run_test()
elif task_number == "2":
  solve_quadratic_equation()
elif task_number == "3":
  calculate_average_of_evens()
elif task_number == "4":
  check_first_letter()
else:
  print("неверный номер задания.")