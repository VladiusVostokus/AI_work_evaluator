from store_api.json_subject_dao import JSONSubjectDAO
from ui.console_ui import ConsoleUI

store = 'jsondb'
evaluation = 'evaluation'
dao = JSONSubjectDAO(store)

ui = ConsoleUI(store, evaluation, dao)
ui.startUI()