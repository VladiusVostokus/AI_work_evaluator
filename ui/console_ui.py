import uuid
from llm_api.llm_api_factory import llm_api
from store_api.json_subject_dao import JSONSubjectDAO
from store_api.task_dto import Task
from work_file_parsers.parser_factory import work_parser
from classroom_api.ClassroomAPI import ClassroomAPI
from classroom_api.build_classroom import build_classroom
import os

class ConsoleUI():
    def __init__(self, store_path: str, evaluation_path: str, storeDAO: JSONSubjectDAO):
        self.store: str = store_path
        self.evaluation: str = evaluation_path
        self.dao: JSONSubjectDAO  = storeDAO
        self.classroom_api: ClassroomAPI = None
        self.actions = {
            's': self.create_subject,
            't': self.create_task,
            'c': self.check_task,
            'q': self.exit_program,
            'rs': self.rename_subject,
            'ut': self.update_task,
            'udb': self.update_db,
        }

    def startUI(self):
        if len(os.listdir(self.store)) == 0:
            print("У базі ще немає дисциплін")
        while(True):
            if not os.path.exists(self.evaluation):
                os.mkdir(self.evaluation)
            print("Оберіть дію:\n" \
            "s - створити дисципліну\n" \
            "t - створити завдання\n" \
            "c - перевірити завдання\n" \
            "rs - перейменувати дисципліну\n" \
            "ut - оновити завдання\n" \
            "q - зупинити роботу програми\n" \
            "udb - оновити локальну базу даних за допомогою Google Classroom"
            )
            choise = input()
            if choise not in self.actions:
                print(f"{choise} некоректна дія, оберіть правильну дію")
                continue
            action = self.actions[choise]
            action()

    def create_subject(self):
        print("Введіть назву дисципліни:")
        subject = input()
        try:
            self.dao.create_subject(subject)
            print(f"Дисципліна {subject} успішно створена\n")
        except Exception as e:
            print(f"Помилка під час створення дисципліни {e}\n")

    def create_task(self):
        pass

    def check_task(self):
        pass

    def exit_program(self):
        print("Завершення роботи програми")
        exit()

    def rename_subject(self):
        pass

    def update_task(self):
        pass

    def update_db(self):
        print("Оновлення бази додасть дисципліни і завдання, яких не було і може оновити завдання існуючих дисциплін\n"\
                  "y - підтвердити оновлення\n" \
                  "n - не оновлювати існуючі завдання, додати лише нові\n" \
                  "q чи будь що інше, щоб відмінити дію")
        confirm = input()
        if confirm == 'q':
            return
        try:
            if self.classroom is None:
                self.classroom = build_classroom()
            data = self.classroom.get_all_tasks()
            if confirm == 'y':
                self.dao.fill_db(data)
            elif confirm == 'n':
                self.dao.fill_db(data, True)
            print("База даних успішно оновлена\n")
        except Exception as e:
            print(f"Помилка під час оновлення бази: {e}\n")