user_info={
    "mathan":{"phone":9876543210,"age":22,"pass":"12345"}
}

def register(u_name,pass_word,ph,age):
    user_info[u_name]={"phone":ph,"age":age,"pass":pass_word}
    return "Register completed..."

def login(user_name,password):
    keys=list(user_info.keys())
    c=0
    for i in range(len(keys)):
        if user_name==keys[i]:
            c=1
            if password==user_info[user_name]["pass"]:
                return "Login Successfully!..."
            else:
                return "Incorrect Password."
    if c==0:
        return "user mot available...."

def user_data(user_name):
    return user_info[user_name]

def reset_pass(user_name,new_pass):
    user_info[user_name]["pass"]=new_pass
    return "Password reset completed..."

def main():
    print("1.LOGIN " \
    "2.REGISTER")
    ch=input("Enter your option value:").lower()
    while True:
        match ch:
            case "1" | "login":
                print("\n","-"*10,"LOGIN PAGE","-"*10)
                user_name=input("Enter user name:")
                password=input("Enter Password:")
                opt=login(user_name,password)
                print(opt)
                match opt:
                    case "Login Successfully!...":
                        print("\n","-"*10,"USER INFORMATION","-"*10)
                        print("Welcome",user_name)
                        print("Your data:",user_data(user_name)) 
                        break
                    case "Incorrect Password.":
                        rs=input("Do you want reset your password?").lower()
                        if rs=="y" or rs=="yes":
                            new_pass=input("Enter your new password:")
                            print(reset_pass(user_name,new_pass))
                            ch=1
                        else:
                            print("Thank you!...bye!...")
                            break
                    case "user mot available....":
                        print("Plese Register...")
                        ch=2
                        
            case "2" | "register":
                print("\n","-"*10,"REGISTER PAGE","-"*10)
                u_name=input("Enter user name:")
                pass_word=input("Enter password:")
                ph=int(input("Enter phone number:"))
                age=int(input("Enter age:"))
                print(register(u_name,pass_word,ph,age))
                ch=1

            case _:
                print("Invalid option!...")
                break
        


if __name__ == "__main__":
    main()