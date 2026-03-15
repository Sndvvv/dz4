import math

print([num**2 for num in range(1,11)])

days = ['Понедельник','Вторник','Среда','Четверг','Пятница','Суббота','Воскресенье']
print({day: i for i, day in enumerate(days, 1)})

lib = ["Django", "FastAPI", "Numpy", "PYTHON", "Pandas", "FASTAPI", "Python", "random"]
print({i.lower() for i in lib})

numbers = [1, 3, 4, 87, 98, 15, 7, 4]
print([num for num in numbers if num % 2 == 0])

print({i: math.factorial(i) for i in range(1, 6)})
