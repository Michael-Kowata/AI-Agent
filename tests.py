import os
from functions.get_files_info import get_files_info
from functions.get_files_content import get_files_content
from functions.write_files import write_files
from functions.run_python_file import run_python_file


#Testing get_files_info
'''
print("Result for current directory:\n" + get_files_info("calculator", "."))
print("Result for 'pkg' directory:\n" + get_files_info("calculator", "pkg"))
print("Result for '/bin' directory:\n" + get_files_info("calculator", "/bin"))
print("Result for '../' directory:\n" + get_files_info("calculator", "../"))
'''

# Testing get_files_info
'''
print(get_files_content("calculator", "lorem.txt") + "\n")

print(get_files_content("calculator", "main.py") + "\n")
print(get_files_content("calculator", "pkg/calculator.py") + "\n")
print(get_files_content("calculator", "/bin/cat") + "\n")
print(get_files_content("calculator", "pkg/does_not_exist.py") + "\n")
'''

# Testing write_files

'''
print(write_files("calculator", "lorem.txt", "wait, this isn't lorem ipsum") + "\n")
print(write_files("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet") + "\n")
print(write_files("calculator", "/tmp/temp.txt", "this should not be allowed") + "\n")
'''

#Testing run_python_file
'''
print(run_python_file("calculator", "main.py") + "\n")
print(run_python_file("calculator", "main.py", ["3 + 5"]) + "\n")
print(run_python_file("calculator", "tests.py") + "\n")
print(run_python_file("calculator", "../main.py") + "\n")
print(run_python_file("calculator", "nonexistent.py") + "\n")
'''
