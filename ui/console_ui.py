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
        subject_name = input()
        try:
            self.dao.create_subject(subject_name)
            print(f"Дисципліна {subject_name} успішно створена\n")
        except Exception as e:
            print(f"Помилка під час створення дисципліни {e}\n")

    def create_task(self):
        print("Оберіть дисципліну(вкажіть назву):")
        subject_name = self.__input_subject_name(should_exist=True)
        if subject_name == 'q': return
    
        print("Введіть ім'я завдання(вкажіть назву):")
        task_name = self.__input_task_name(subject_name=subject_name, should_exist=False)
        if task_name == 'q': return

        print("Додайте опис завдання(вкажіть шлях до файлу):")
        description_path = self.__input_path_that_exist()
        if description_path == 'q': return

        print("Додайте критерії оцінювання(вкажіть шлях до файлу):")
        criteria_path = self.__input_path_that_exist()
        if criteria_path == 'q': return

        description: str
        criteria: str

        desc_parser = work_parser(description_path)
        description = desc_parser.get_parsed_data()

        crit_parser = work_parser(criteria_path)
        criteria = crit_parser.get_parsed_data()
    
        task = Task(task_name, description, criteria)
        try:
            self.dao.create_task(task, subject_name)
            print(f"Завдання {task_name} для дисципліни {subject_name} успішно створене\n")
        except Exception as e:
            print(f"Помилка під час створення завдання {e}\n")
            return

    def check_task(self):
        print("Оберіть дисципліну(вкажіть назву):")
        subject_name = self.__input_subject_name(should_exist=True)
        if subject_name == 'q': return
    
        print("Оберіть завдання для перевірки(вкажіть назву):")
        task_name = self.__input_task_name(subject_name=subject_name, should_exist=True)
        if task_name == 'q': return
    
        print("Введіть шлях до файлу роботи:")
        task_path = self.__input_path_that_exist()
        if task_path == 'q': return
    
        print("Введіть ім'я мовної моделі, яку хочете використати:")
        llm_name = input()
        llm = llm_api(llm_name)
    
        try:
            task = self.dao.get_task_data(subject_name, task_name)
            llm.form_message(subject_name, task_path, task)
            llm.make_request()
            short_id = str(uuid.uuid4().fields[-1])[:5]
            llm_name = llm_name.replace(':','-')
            evaluation_path = f'{self.evaluation}/{subject_name} {task_name} {llm_name}-{short_id}.txt'
            evaluation_result = llm.get_response()
            print(evaluation_result + '\n')
            with open(evaluation_path, 'w', encoding='utf-8') as f:
                f.write(evaluation_result)
        except Exception as e:
            print(f"Помилка під час перевірки завдання {e}\n")

    def exit_program(self):
        print("Завершення роботи програми")
        exit()

    def rename_subject(self):
        print('Введіть назву дисципліни, яку хочете оновити')
        old_subject_name = self.__input_subject_name(should_exist=True)
        if old_subject_name == 'q': return
        
        print('Введіть нову назву дисципліни')
        new_subject_name = self.__input_subject_name(should_exist=False)
        if new_subject_name == 'q': return
        try:
            self.dao.rename_subject(old_subject_name, new_subject_name)
            print(f"Дисципліну {old_subject_name} перейменовано в {new_subject_name}\n")
        except Exception as e:
            print(f"Помилка під час перейменування дисципліни: {e}\n")

    def update_task(self):
        print("Введіть ім'я дисципліни:")
        subject_name = self.__input_subject_name(should_exist=True)
        if subject_name == 'q': return
    
        print("Оберіть завдання, яке хочете оновити (вкажіть назву):")
        old_task_name = self.__input_task_name(subject_name=subject_name, should_exist=True)
        if old_task_name == 'q': return
    
        print("Введіть нове ім'я завдання, або натисніть Enter, якщо не хочете міняти назву")
        new_task_name = self.__input_task_name(subject_name=subject_name, should_exist=False)
        if new_task_name == 'q': return

        print("Вкажіть шлях до файлу нового опису завдання, або натисніть Enter, якщо не хочете міняти")
        new_descr_path = self.__input_path_that_exist()
        if new_descr_path == 'q': return
        new_description = self.__get_file_content(new_descr_path)
    
        print("Вкажіть шлях до файлу нових критеріїв завдання, або натисніть Enter, якщо не хочете міняти")
        new_crit_path = self.__input_path_that_exist()
        if new_crit_path == 'q': return

        new_criteria = self.__get_file_content(new_crit_path)

        task = Task(new_task_name, new_description, new_criteria)
        try:
            self.dao.update_task(subject_name, old_task_name, task)
            print("Завдання успішно оновлене\n")
        except Exception as e:
            print(f"Помилка під час оновлення дисципліни: {e}\n")

    def update_db(self):
        print("Оновлення бази додасть дисципліни і завдання, яких не було і може оновити завдання існуючих дисциплін\n"\
                  "y - підтвердити оновлення\n" \
                  "n - не оновлювати існуючі завдання, додати лише нові\n" \
                  "q чи будь що інше, щоб відмінити дію")
        confirm = input()
        if confirm == 'q':
            return
        try:
            if self.classroom_api is None:
                self.classroom_api = build_classroom()
            data = self.classroom_api.get_all_tasks()
            if confirm == 'y':
                self.dao.fill_db(data)
            elif confirm == 'n':
                self.dao.fill_db(data, True)
            print("База даних успішно оновлена\n")
        except Exception as e:
            print(f"Помилка під час оновлення бази: {e}\n")

    def __get_file_content(self, path: str) -> str:
        if path != "":
            parser = work_parser(path)
            content = parser.get_parsed_data()
            return content
        else:
            return ''

    def __input_subject_name(self, should_exist: bool) -> str:
        subject_name = input()
        if subject_name == 'q': return 'q'
        if should_exist:
            while (not self.dao.is_subject_exist(subject_name)):
                print(f"Дисципліни {subject_name} не існує, введіть іншу назву, або q - щоб повернутися назад")
                subject_name = input()
                if (subject_name == 'q'): return 'q'
        else:
            while (self.dao.is_subject_exist(subject_name)):
                print(f"Дисципліни {subject_name} вже існує, введіть іншу назву, або q - щоб повернутися назад")
                subject_name = input()
                if subject_name == 'q': return 'q'
        return subject_name


    def __input_path_that_exist(self) -> str:
        path = input()
        while((not os.path.exists(path)) and path != ""):
            print(f"Файл {path} не існує, введіть інший шлях, або" \
                    "q - щоб повернутися назад чи натисніть Enter, якщо не хочете міняти")
            path = input()
            if (path) == 'q': return 'q'
        return path

    def __input_task_name(self, subject_name, should_exist: bool):
        task_name = input()
        if task_name == 'q': return 'q'
        if should_exist:
            while (not self.dao.is_task_exist(subject_name, task_name)):
                print(f"Завдання {task_name} не існує, введіть іншу назву, або q - щоб повернутися назад")
                task_name = input()
                if (task_name == 'q'): return 'q'
        else:
            while (self.dao.is_task_exist(subject_name, task_name)):
                print(f"Завдання {task_name} вже існує, введіть іншу назву, або q - щоб повернутися назад")
                task_name = input()
                if (task_name == 'q'): return 'q'
        return task_name
        