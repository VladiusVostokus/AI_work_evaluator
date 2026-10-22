from state_machine import State

class ConsoleUI():
    def __init__(self, state: State):
        self.__state = state