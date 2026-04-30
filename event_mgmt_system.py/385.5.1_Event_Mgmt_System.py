# 385.5.1 Event Mgmt System
# Imports
import datetime

def main():
    while True:
        print('\n Event Management System')
        print('1. Add Event')
        print('2. List Events')
        print('3. Quit')


        choice = input('Enter your choice:')

        if choice == "1":
            print('Add Event')
        elif choice == '2':
            print('List Events')
        elif choice == '3':
            print('Program has been closed. Goodbye')
            break
        else:
            print('Invalid Option. Try again.')


# This makes sure if imported function doesn't automatically run on import
if __name__ == '__main__':
    main()

