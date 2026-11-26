from store_api.json_subject_dao import JSONSubjectDAO
from ui.console_ui import ConsoleUI

store_path = 'jsondb_a'
evaluation_path = 'evaluation'
store_dao = JSONSubjectDAO(store_path)

ui = ConsoleUI(evaluation_path, store_dao)
ui.startUI()