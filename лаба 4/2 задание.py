# TODO импортировать необходимые молули
import csv #подключение/импорт библиотеки
import json

INPUT_FILENAME = "input.csv" #названия переменных файлами
OUTPUT_FILENAME = "output.json"


def task() -> None: #создаем функцию и пишим none, говоря о том,что функция вернет ничего, нет return
    with open(INPUT_FILENAME, 'r') as csv_file: #open, открываем файл по указанной переменной и перед пишим with чтобы она его потом закрыла, пишим r чтобы функция только читала текст, as csv_file - это "и назови этот файл csv_file"
        c = csv.DictReader(csv_file) #пишим переменную с, и говорим ей чтобы она была словарем из файла csv_file
        data = list(c) #делаем из словаря список

    with open(OUTPUT_FILENAME, 'w') as json_file: #open, открываем файл по указанной переменной и перед пишим with чтобы она его потом закрыла, пишим w чтобы функция открывала файл для записи, as json_file - это "и назови этот файл json_file"
        json.dump(data, json_file, indent=4) #из библиотеки, функцией dump выгружаем то, что в скобках, а именно список словарей - data, куда выгружать - json_file, с отступом в 4 пробела

if __name__ == '__main__':
    # Нужно для проверки
    task()

    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")
