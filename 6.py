    # p 6

    import os   # operating system
    from datetime import datetime  # present date and time

    class JournalManager:

        def __init__(self):
            self.filename = "journal.txt"

        # Create File (x mode)
        def create_file(self):
            try:
                with open(self.filename, "x"):
                    print("Journal File Created!")
            except FileExistsError:
                pass

        # Add Entry (a mode)
        def add_entry(self):
            try:
                entry = input("Enter Journal Entry: ")
                date = datetime.now().strftime("%d-%m-%Y")

                with open(self.filename, "a") as file:
                    file.write(date + " : " + entry + "\n")

                print("Entry Added Successfully!")

            except PermissionError:
                print("Permission Denied!")

            except:
                print("Something went wrong!")

        # View Entries (r mode)
        def view_entries(self):
            try:
                with open(self.filename, "r") as file:
                    data = file.read()

                    if data == "":
                        print("No Entries Found!")
                    else:
                        print("\n----- Journal Entries -----")
                        print(data)

            except FileNotFoundError:
                print("Journal File Not Found!")

            except PermissionError:
                print("Permission Denied!")

        # Search Entry (r mode)
        def search_entry(self):
            try:
                word = input("Enter Keyword or Date: ")
                found = False

                with open(self.filename, "r") as file:
                    for line in file:
                        if word.lower() in line.lower():
                            print(line)
                            found = True

                if not found:
                    print("Entry Not Found!")

            except FileNotFoundError:
                print("Journal File Not Found!")

            except PermissionError:
                print("Permission Denied!")

        # Delete All Entries (w mode)
        def delete_entries(self):
            choice = input("Delete All Entries? (yes/no): ")

            if choice.lower() == "yes":
                try:
                    with open(self.filename, "w") as file:
                        pass
                    print("All Entries Deleted!")

                except PermissionError:
                    print("Permission Denied!")

                except:
                    print("Error!")
            else:
                print("Delete Cancelled!")


    # Object
    journal = JournalManager()
    journal.create_file()

    while True:

        print("\n===== Personal Journal Manager =====")
        print("1. Add New Entry")
        print("2. View All Entries")
        print("3. Search Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            journal.add_entry()

        elif choice == "2":
            journal.view_entries()

        elif choice == "3":
            journal.search_entry()

        elif choice == "4":
            journal.delete_entries()

        elif choice == "5":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")