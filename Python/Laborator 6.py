#Упражнение 1. Подсчет строк
#Напишите функцию, которая подсчитывает количество строк в файле.
#Входные данные: def count_lines(filename: str) -> int
#Выходные данные: int - количество строк в файле
#Ограничения:
#• Размер файла ≤ 10 МБ
#• Подсчитываются пустые строки
#Пример: count_lines("file.txt") → 4
def count_lines(filename: str) -> int:
    file = open(filename, "r", encoding="utf-8")
    count = 0

    for line in file:
        count = count + 1

    file.close()
    return count

''''Упражнение 2. Копирование файла
Напишите функцию, которая копирует исходный файл в целевой.
Входные данные: def copy_file(source: str, dest: str) -> bool
Выходные данные: True, если копирование прошло успешно, False в противном случае
Ограничения:
• Нет функции shutil
• Поддержка бинарных файлов
Пример: copy_file("a.txt", "b.txt") → True'''

def copy_file(source: str, dest: str) -> bool:
    try:
        file1 = open(source, "rb")
        file2 = open(dest, "wb")

        data = file1.read()
        file2.write(data)

        file1.close()
        file2.close()

        return True
    except:
        return False
'''Упражнение 3. Поиск слова в файле'''

def find_word(filename: str, word: str) -> list:
    file = open(filename, "r", encoding="utf-8")
    result = []
    line_number = 1

    word = word.lower()

    for line in file:
        words = line.lower().split()

        if word in words:
            result.append(line_number)

        line_number = line_number + 1

    file.close()
    return result

'''Упражнение 4. Статистика файла'''
def file_stats(filename: str) -> dict:
    file = open(filename, "r", encoding="utf-8")
    text = file.read()
    file.close()

    lines = text.split("\n")
    words = text.split()
    chars = len(text)

    file = open(filename, "rb")
    data = file.read()
    file.close()

    bytes_count = len(data)

    return {
        "lines": len(lines),
        "words": len(words),
        "chars": chars,
        "bytes": bytes_count
    }

'''Упражнение 5. Слияние файлов'''
def merge_files(files: list, output: str, sep: str):
    out = open(output, "w", encoding="utf-8")
    first_file = True

    for filename in files:
        try:
            file = open(filename, "r", encoding="utf-8")
            text = file.read()
            file.close()

            if first_file == False:
                out.write(sep)

            out.write(text)
            first_file = False

        except:
            pass

    out.close()
'''Тестирование функций'''
print(count_lines("fisier.txt"))
print(copy_file("a.txt", "b.txt"))
print(find_word("text.txt", "Python"))
print(file_stats("text.txt"))

merge_files(["a.txt", "b.txt"], "out.txt", "\n---\n")

'''Упражнение 6. Среднее значение в CSV файле'''
import csv

def csv_average(filename: str, col: str) -> float:
    file = open(filename, "r", encoding="utf-8")
    reader = csv.DictReader(file)

    summa = 0
    count = 0

    for row in reader:
        try:
            value = row[col]
            number = float(value)

            summa = summa + number
            count = count + 1
        except:
            pass

    file.close()

    if count == 0:
        return 0

    average = summa / count
    return average

'''Упражнение 7. Ротация логов'''
import os

class RotatingLog:
    def __init__(self, filename, max_size, max_files):
        self.filename = filename
        self.max_size = max_size
        self.max_files = max_files

    def write(self, msg):
        file = open(self.filename, "a", encoding="utf-8")
        file.write(msg + "\n")
        file.close()

        size = os.path.getsize(self.filename)

        if size > self.max_size:
            self.rotate()

    def rotate(self):
        i = self.max_files - 1

        while i >= 1:
            old_name = self.filename + "." + str(i)
            new_name = self.filename + "." + str(i + 1)

            if os.path.exists(old_name):
                os.rename(old_name, new_name)

            i = i - 1

        os.rename(self.filename, self.filename + ".1")


'''Упражнение 8. Сравнение файлов'''
def file_diff(f1: str, f2: str) -> list:
    file1 = open(f1, "r", encoding="utf-8")
    file2 = open(f2, "r", encoding="utf-8")

    lines1 = file1.readlines()
    lines2 = file2.readlines()

    file1.close()
    file2.close()

    result = []

    i = 0

    while i < len(lines1) or i < len(lines2):
        line_number = i + 1

        if i >= len(lines1):
            result.append(("+", line_number, lines2[i].strip()))
        elif i >= len(lines2):
            result.append(("-", line_number, lines1[i].strip()))
        elif lines1[i] != lines2[i]:
            result.append(("-", line_number, lines1[i].strip()))
            result.append(("+", line_number, lines2[i].strip()))

        i = i + 1

    return result

'''Упражнение 9. Сериализация объектов в JSON'''
import json
from datetime import datetime
from decimal import Decimal

def to_json(obj):
    if type(obj) == datetime:
        return {"type": "datetime", "value": obj.isoformat()}

    if type(obj) == set:
        return {"type": "set", "value": list(obj)}

    if type(obj) == bytes:
        return {"type": "bytes", "value": obj.decode("utf-8")}

    if type(obj) == Decimal:
        return {"type": "Decimal", "value": str(obj)}


def from_json(obj):
    if "type" in obj:
        if obj["type"] == "datetime":
            return datetime.fromisoformat(obj["value"])

        if obj["type"] == "set":
            return set(obj["value"])

        if obj["type"] == "bytes":
            return obj["value"].encode("utf-8")

        if obj["type"] == "Decimal":
            return Decimal(obj["value"])

    return obj


def save_objects(filename, objects):
    file = open(filename, "w", encoding="utf-8")
    json.dump(objects, file, default=to_json)
    file.close()


def load_objects(filename):
    file = open(filename, "r", encoding="utf-8")
    objects = json.load(file, object_hook=from_json)
    file.close()

    return objects

'''Упражнение 10. Наблюдатель за файлом'''

class FileWatcher:
    def __init__(self, filename):
        self.filename = filename
        self.size = os.path.getsize(filename)
        self.time = os.path.getmtime(filename)

    def check(self) -> bool:
        new_size = os.path.getsize(self.filename)
        new_time = os.path.getmtime(self.filename)

        if new_size != self.size or new_time != self.time:
            self.size = new_size
            self.time = new_time
            return True

        return False

    def get_changes(self) -> tuple:
        return (self.size, self.time)

'''Тестирование классов и функций''' 
log = RotatingLog("app.log", 100, 3)
log.write("Привет")

watcher = FileWatcher("app.log")
print(watcher.check())
print(watcher.get_changes())