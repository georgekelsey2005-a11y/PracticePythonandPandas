

"""
def translate(phrase):
    translation = ""
    for letter in phrase:
        if letter in "AEIOU":
            translation += "G"
        elif letter in "aeiou":
            translation += "g"
        else:
            translation += letter

    return translation

print(translate(input("Enter a phrase:")))
"""
#This is the translation function

"""
Yo how is it going
"""


"""

try:
    var = 10/0
    number = int(input("ENter a number"))
    print(number)
except ZeroDivisionError as err:
    print(err)

except ValueError:
    print("Invalid input")

"""


"""
employee_file = open("employee.txt", "r")
if employee_file.readable():
    print(employee_file.read())
else:
    print("File is not readable")
employee_file.close()

"""
"""
try:
    with open("employee.txt", "x") as file:
        file.write("Toby - Human Resources")

except FileExistsError:
    print("File already exists")
"""

"""
employee_file = open("employee.txt", "w")

employee_file.write("Toby - Human Resources")
employee_file.write("\nJim - Salesman")
employee_file.write("\nDwight - Salesman")
employee_file.write("\nPam - Receptionist")
employee_file.write("\nMichael - Manager")
employee_file.write("\nOscar - Accountant")

employee_file.close()

"""

