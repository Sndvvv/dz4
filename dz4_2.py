def gen_num():
    num = 2
    while True:
        simple = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                simple = False
                break
        if simple:
            yield num
        num += 1

gen = gen_num()
for el in range(10):
    print(next(gen))