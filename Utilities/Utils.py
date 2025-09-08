import logging
import os
from datetime import datetime
from urllib import request
import openpyxl

def get_logger(folder, pagename, name: str = "automation_logger", log_level=logging.DEBUG) -> logging.Logger:
    # Set base log folder path
    log_folder_path = os.path.join("..", pagename, folder)

    # Ensure the folder exists
    if not os.path.exists(log_folder_path):
        os.makedirs(log_folder_path)

    # Build log file path
    log_file = os.path.join(log_folder_path, f"{pagename}_{datetime.now().strftime('%Y-%m-%d')}.log")

    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(log_level)

    # Avoid adding handlers multiple times
    if not logger.handlers:
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(log_level)

        # File handler
        file_handler = logging.FileHandler(log_file, mode='a')
        file_handler.setLevel(log_level)

        # Formatter
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        # Add handlers
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger

def get_current_testcase_name():
    return request.node.name



def read_excel():
    filepath = './Testdata/testdata.xlsx'
    workbook = openpyxl.load_workbook(filepath)
    sheet = workbook.active
    return sheet

def get_required_data(test_case_name, column_name):
    sheet = read_excel()
    row_count = sheet.max_row
    col_count = sheet.max_column

    # Find column index
    column_index = None
    for col in range(1, col_count + 1):
        if sheet.cell(1, col).value == column_name:
            column_index = col
            break

    if column_index is None:
        raise ValueError(f"Column '{column_name}' not found.")

    # search test case name that is present in same row as the data present
    for row in range(2, row_count + 1):
        if sheet.cell(row, 1).value == test_case_name:
            return sheet.cell(row, column_index).value

    # raise exception if data does not match
    raise ValueError(f"Test case '{test_case_name}' not found.")