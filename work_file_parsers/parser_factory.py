from work_file_parsers.pdf_parser import PdfParser
from work_file_parsers.docx_parser import DocxParser
from interfaces.work_parser import WorkParser
from utils.get_file_format import get_file_format

parsers_formats = {
    'pdf': PdfParser,
    'docx': DocxParser,
}

def work_parser(file_name: str) -> WorkParser:
    format = get_file_format(file_name)
    if format in parsers_formats:
        parser = parsers_formats[format]
        return parser(file_name)
    else:
        return None
