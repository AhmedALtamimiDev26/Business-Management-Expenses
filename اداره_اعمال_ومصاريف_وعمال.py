from enum import IntEnum


class Day(IntEnum):
    SATERDAY = 1
    SUNDAY = 2
    MONDAY = 3
    TUESDAY = 4
    WEDNESDAY = 5
    THURSDAY = 6
    FRIDAY = 7


class STRinfo:
    def __init__(self):
        self.firstname = ""
        self.lastname = ""
        self.age = 0
        self.phonenumber = 0


def printDay(d):
    if d == Day.SATERDAY:
        print("SATERDAY", end="")
    elif d == Day.SUNDAY:
        print("SUNDAY", end="")
    elif d == Day.MONDAY:
        print("MONDAY", end="")
    elif d == Day.TUESDAY:
        print("TUESDAY", end="")
    elif d == Day.WEDNESDAY:
        print("WEDNESDAY", end="")
    elif d == Day.THURSDAY:
        print("THURSDAY", end="")
    elif d == Day.FRIDAY:
        print("FRIDAY", end="")


def ExpenseManagementProgram():
    again = "y"

    while again.lower() == "y":

        print("======Expense Mangement Program======")

        print("choose the day")
        print("1=sater day")
        print("2=sun day")
        print("3=mon day")
        print("4=tues day")
        print("5=wednes day")
        print("6=thersday")
        print("7=fri day")

        print("ENTERDAY CHOICE")
        daychoice = new_func()

        today = Day(daychoice)

        print("Enter date(day month year)")
        day = int(input("Day   : "))
        month = int(input("Month : "))
        year = int(input("Year  : "))

        print("Enter the income")
        income = float(input())

        print("Enter the expenses")
        expenses = float(input())

        profit = income - expenses

        print("\n----------DailyReport----------")

        print("Day: ", end="")
        printDay(today)

        print("\nDate:", day, month, year)

        print("income:", income)
        print("Expenses:", expenses)

        if profit >= 0:
            print("profit :", profit)
        else:
            print("loos:", profit)

        if today == Day.FRIDAY:
            today = Day.SATERDAY
        else:
            today = Day(today + 1)

        day += 1

        print("DO yuo want to enter data for next day?(y/n)")
        again = input()

        print("=" * 70)

def new_func():
    daychoice = int(input())
    return daychoice


def ReadInfo(info):
    print("please enter your first name")
    info.firstname = input()

    print("please enter your last name")
    info.lastname = input()

    print("please enter your age")
    info.age = int(input())

    print("please enter your phone number")
    info.phonenumber = int(input())


def printInfo(info):
    print("********★***********★***********★***********★")
    print("first name:", info.firstname)
    print("last name:", info.lastname)
    print("Age:", info.age)
    print("Fone:", info.phonenumber)


def ReadPersonInfo(Person, NumberOfPersones):
    print("How many Persones?")
    NumberOfPersones = int(input())

    for i in range(NumberOfPersones):
        print(f"Please Enter Persones[{i + 1}] info:")
        ReadInfo(Person[i])

    return NumberOfPersones 
def PrintPersonInfo(Person, NumberOfPersones):
    print("\n========== Persons Information ==========\n")

    for i in range(NumberOfPersones):
        print(f"Person [{i + 1}]")
        printInfo(Person[i])
        print("----------------------------------------")


def PersonInformationProgram():
    MAX = 100

    Person = [STRinfo() for _ in range(MAX)]

    NumberOfPersones = 0

    NumberOfPersones = ReadPersonInfo(Person, NumberOfPersones)

    PrintPersonInfo(Person, NumberOfPersones)


def MainMenu():
    while True:

        print("\n===================================")
        print("          MAIN MENU")
        print("===================================")
        print("1. Expense Management Program")
        print("2. Person Information Program")
        print("0. Exit")
        print("===================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            ExpenseManagementProgram()

        elif choice == "2":
            PersonInformationProgram()

        elif choice == "0":
            print("Thank you for using the program.")
            break

        else:
            print("Invalid choice, please try again.")


def main():
    MainMenu()


if __name__ == "__main__":
    main()

