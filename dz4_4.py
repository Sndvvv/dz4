def deco(rect_square):
    def wrapper(*args, **kwargs):
        print(f'Функция {rect_square.__name__} была вызвана с аргументами: ')
        print("Позиционные аргументы: ", args)
        print("Именнованные аргументы: ", kwargs)
        return print("Площадь прямоугольника: ", rect_square(*args , **kwargs))
    return wrapper

@deco
def rect_square(height, width):
    return height * width

print(rect_square(5,4))