from abc import ABC, abstractmethod

class SubjectDAO(ABC):
    @abstractmethod
    def create_subject(name: str):
        pass

    def get_subject_data(name: str):
        pass