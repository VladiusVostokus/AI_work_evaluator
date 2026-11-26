
def get_file_format(filename: str) -> str:
    file_parts = filename.split('.')
    format = file_parts[-1]
    return format
