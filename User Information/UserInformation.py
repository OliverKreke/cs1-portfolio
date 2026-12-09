#UserInformation.py

"""This program will prompt the user for pieces of information then display the given information."""


class UserInformation:
    """UserInfromation will be used to get and store user information"""
    
    def __init__(self, UserFirstName, UserLastName, UserStreetAddress, UserTown, UserState, UserEmail):
        self.UserFirstName = UserFirstName
        self.UserLastName =  UserLastName
        self.UserStreetAddress = UserStreetAddress
        self.UserTown = UserTown
        self.UserState = UserState
        self.UserEmail = UserEmail
        
    def DisplayName(self):
        """This method prints the users names in this form(last name, first name)"""
        print(f"{self.UserLastName.upper()}, {self.UserFirstName.upper()}")

    def DisplayAddress(self):
        """This method displays the rest of the information"""
        print(f"{self.UserStreetAddress.upper()}")
        print(f"{self.UserTown.upper()}, {self.UserState.upper()}")
        print(f"{self.UserEmail}")
        
stop = input("Enter stop to end. Press any key + ENTER to continue.").lower()
user = 0
while stop != "stop":
    firstname = input("Enter your first name:")
    lastname = input("Enter your last name:")
    address = input("Enter your street address:")
    town = input("Enter your town:")
    state = input("Enter your state:")
    email = input("Enter your email address:")
    
    info = UserInformation(firstname, lastname, address, town, state, email)
    
    user += 1
    
    print()
    
    print(f"User {user}:")
    info.DisplayName()
    info.DisplayAddress()
    
    print()
    
    stop = input("Enter stop to end. Press any key + ENTER to continue.").lower()
    
    