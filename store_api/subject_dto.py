from dataclasses import dataclass
from store_api.task_dto import Task

@dataclass
class Subject:
    name: str
    tasks: list[Task]