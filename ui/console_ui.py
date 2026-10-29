import uuid
from llm_api.llm_api_factory import llm_api
from store_api.json_subject_dao import JSONSubjectDAO
from store_api.task_dto import Task
from work_file_parsers.parser_factory import work_parser
from classroom_api.ClassroomAPI import ClassroomAPI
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
        pass