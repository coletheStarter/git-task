"""
Starting template for creating an email simulator program using
classes, methods, and functions.

This template provides a foundational structure to develop your own
email simulator. It includes placeholder functions and conditional statements
with 'pass' statements to prevent crashes due to missing logic.
Replace these 'pass' statements with your implementation once you've added
the required functionality to each conditional statement and function.

Note: Throughout the code, update comments to reflect the changes and logic
you implement for each function and method.
"""

# --- OOP Email Simulator --- #

# --- Email Class --- #
# Created the class, constructor and methods to create a new Email object.


class Mail:
    def __init__(self, email_address, subject_line, email_content):
        # Initialise the instance variables for each email.
        self.email_address = email_address
        self.subject_line = subject_line
        self.email_content = email_content
        self.has_been_read = False

# Created the 'mark_as_read()' method to change the
# initialised value of the 'has_been_read' instance variable
    def mark_as_read(self):
        self.has_been_read = True
        return self.has_been_read


# --- Functions --- #


def populate_inbox(inbox_list):
    """Created 3 sample emails by creating objects
      of the Mail class and add them to the list passed into the argument"""
    email_number1 = Mail("mole_1@gmail.com", "Meeting reminder",
                         "This is a email just to confirm the scheduled"
                         " meeting that we have for 12h00 tomorrow at "
                         "Bootlegger\n\nKind regards\nManagement")
    email_number2 = Mail("tole_meyns1123@gmail.com", "Payment Notification",
                         "Dear Mr Heynes,\n\n This email"
                         " serves as notification "
                         "that a payment has been made into your bank account."
                         "Please log in to your banking"
                         " app to see full details"
                         "\n\nKind regards\nCapitec Team")
    email_number3 = Mail("JosiahEzekiel.1@gmail.com", "ID collection",
                         "Good day Mr Heynes,\n\n"
                         "Your ID Smartcard is ready for"
                         " collection at Home Affairs George"
                         "\n\nFeel free to contact us for "
                         "any inquiries at : 0448054100\n\n"
                         "Kind regards\nHome Affairs Management")
    new_list = [email_number1, email_number2, email_number3]
    inbox_list.extend(new_list)
    return inbox_list


def list_emails(inbox_list):
    """This function prints the subject line with it's index for
    users to see"""
    for index, email in enumerate(inbox_list):
        print(f"{index} {email.subject_line}")


def read_email(index):
    """Created a function that displays the email_address, subject_line,
    and email_content attributes for the selected email.
    After displaying these details, used the 'mark_as_read()' method
    to set its 'has_been_read' instance variable to True."""
    print(f"From: {inbox[index].email_address}")
    print(f"Subject: {inbox[index].subject_line}")
    print(f"\nMessage: {inbox[index].email_content}")
    read = inbox[index].mark_as_read()
    return read


def view_unread_emails(inbox_list):
    """Created a function that displays all unread Email object subject lines
    along with their corresponding index numbers.
    The list of displayed emails should update as emails are read."""
    for index, email in enumerate(inbox_list):
        if email.has_been_read is False:
            print(f"{index} {email.subject_line}")
    return inbox_list


# Initialised an empty list to store the email objects.
inbox = []

# --- Email Program --- #

# Created the populate_inbox function to pre-load emails to the inbox
populate_inbox(inbox)

# Displaying the menu options for each iteration of the loop.
while True:
    try:
        user_choice = int(
            input(
                """\nWould you like to:
        1. Read an email
        2. View unread emails
        3. Quit application

        Enter integer(1-3) selection : """
            )
            )
        if user_choice == 1:
            # Added logic if the user chooses to read an email
            list_emails(inbox)
            email_2_read = int(input("\nPlease insert the E-mail"
                                     " number(0-2) to"
                                     "select which email you want to read:"))
            if email_2_read in range(len(inbox)):
                read_email(email_2_read)
            else:
                print("Invalid input, please try again")
        elif user_choice == 2:
            # Control statement in the case that there are no unread emails.
            if all(email.has_been_read for email in inbox):
                print("There are no unread emails.")
            else:
                view_unread_emails(inbox)
                choose_inbox = int(input("Please insert the E-mail number"
                                         "(0-2 as it appears on screen) to"
                                         "select which email"
                                         " you want to read:"))
                if (inbox[choose_inbox].has_been_read
                   is False and choose_inbox in range(len(inbox))):
                    read_email(choose_inbox)
                else:
                    print("Invalid choice, please try again")
        elif user_choice == 3:
            # Added a break to exit the loop thereby quitting the application.
            break
        else:
            print("\nOops - incorrect input."
                  " Please enter from the given input")
    # Exception handling for the instance of a ValueError
    except ValueError:
        print("Please enter requested integer input")
