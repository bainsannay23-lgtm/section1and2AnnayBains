def validate_login():
    correct_username = "adminKE"
    correct_password = "254Secure"
    input_username = input("Enter username: ")
    input_password = input("Enter password: ")
    
    if input_username == correct_username and input_password == correct_password:
        print("Access Granted")
    else:
        print("Invalid Credentials")

if __name__ == "__main__":
    validate_login()