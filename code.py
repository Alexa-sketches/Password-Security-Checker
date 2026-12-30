#Python Code For Password Security Check
def Pass_Security_Check(password):
    if len(password)<8 :
        return" Less Characters, your Password is weak\n " f" Suggestion : {password}12As#@44qw, g{password}how@#X33EA1"
    if not any(char.isdigit() for char in password):
        return" No Numbers, your Password is weak\n " f" Suggestion : 1{password}3, 5{password}7"
    if not any(char.isupper() for char in password):
        return" No uppercase alphabet, your Password is weak\n " f" Suggestion : U{password}Z, K{password}M"
    if not any(char.islower() for char in password):
        return" No lowercase alphabet, your Password is weak " f" Suggestion : u{password}j, g{password}a"
    if not any(char in "!@#$%^&*()_?/><~{}/" for char in password):
        return" No special character, your Password is weak " f"Suggestions : !@#{password}, %^${password}"
    return f" Your Password {password} Is Very Strong. Congratts !! "


def pass_checker():
    while True :
        password= input("Please Enter Your Password Sir:  Or Enter (Y) to exit ")
        if password.upper()=="Y" :
            print(" Thanks For Using Our Tool")
            break 
        check=Pass_Security_Check(password)
        print(check)       
if __name__ == "__main__":
    pass_checker()

        

        
        
