from exceptions import InappropirateUsernameError, UserNotFoundError
import api

def get_github_username() -> str:
    """This function recieves a github username and checks if the recieved username meets the rules. The rules are:
    1. It couldn't be empty
    2. It couldn't be more than 39 characters ( Due to github restrictions )
    3. It couldn't start with a hyphen ( Due to github restrictions )
    4. It couldn't end with a hyphen ( Due to github restrictions )
    5. it couldn't consist of consecutive hyphens ( Due to github restrictions )
    6. It could only consist of alphabets, numbers and hyphens. ( Due to github restrictions )
    7. It couldn't be a reserved username by github ( Due to github restrictions )

    NOTE: This function doesn't check if the username is reserved by github.
    """

    USER = input("Enter the username of the github profile: ")
    USER = USER.strip()

    # Adding two empty lines for a better view
    print("\n\n")

    # Checking USER

    ## Checking if it's being empty
    if not USER:
        raise InappropirateUsernameError("The username couldn't be empty")

    ## Checking if the USER's length being longer than the maximum possible legnth of a github USERname ( Github doesn't allow a USER to create a USER with more than 39 characters)
    if len(USER) > 39:
        raise InappropirateUsernameError("The username's length couldnt be more than 39 characters!")

    ## Checking the letters of the USERname
    if USER.startswith("-") or USER.endswith("-"):
        raise InappropirateUsernameError("A github username couldn't start or end with a hyphen!")

    ## Checking each letter
    was_previous_hyphen = False # A github username couldn't consist of consecutive hyphens

    for letter in USER:
        if letter.isalpha():
            was_previous_hyphen = False
        elif letter.isnumeric():
            was_previous_hyphen = False
        elif letter == "-":
            if was_previous_hyphen:
                raise InappropirateUsernameError("A github username couldn't consist of consecutive hyphens")
            # If the previous letter wasn't a hyphen
            was_previous_hyphen = True

    # Returning the username
    return USER

def main() -> None:
    try:
        user_data = api.RequestUserData(get_github_username())

        # Printing important information
        for key, value in user_data.important_user_data.items():
            if not isinstance(value, dict):
                print(f"{key}: {value}")
            else:
                for key2, value2 in value.items():
                    print(f"{key2}: {value2}")
    except UserNotFoundError:
        print("Your requested user doesn't exist!")

if __name__ == "__main__":
    main()