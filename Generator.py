def read_file_lines(file_path):
    with open(file_path, "r")as file:
        for line in file:
            yield line

x=read_file_lines(file_path="file.txt")
print(next(x))
print(next(x))
print(next(x))
print(next(x))
