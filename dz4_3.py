def file_update(text, file_name):
    with open(file_name, 'a', encoding='utf-8') as f:
        f.write(text + '\n')

    with open(file_name, 'r', encoding='utf-8') as f:
        lines = f.readlines()

        for line_num, line in enumerate(lines):
            if (line_num+1) % 2 == 0:
                print(f"Строка {line_num + 1}: {line}")


file_update("Hello world", "file1.txt")