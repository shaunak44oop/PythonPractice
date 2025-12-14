import csv
import json


class TextReader:
    def __init__(self, filename):
        self.filename=filename
    def read(self):
        with open(self.filename, "r", encoding="utf-8") as file:
            for line in file.readlines():
                print(line)

class CSVReader:
    def __init__(self, filename):
        self.filename=filename
    def read(self):
        with open(self.filename, "r", encoding="utf-8") as file:
            csv.DictReader(file)

class JSONReader:
    def __init__(self, filename):
        self.filename = filename
    def read(self):
        with open(self.filename, "r", encoding="utf-8") as file:
            json.load(file)


if __name__=="__main__":
    readers=[TextReader("file.txt"), CSVReader("file.csv"), JSONReader("file.json")]

    for reader in readers:
        reader.read()