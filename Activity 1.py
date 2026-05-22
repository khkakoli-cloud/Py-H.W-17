def shutdown(s):

    if s == "yes":
        return "Program shut down"
    elif s == "no":
        return "Program abort"
    else:
        return "Sorry"
    
user_input = input("Enter yes or no: ")

print(shutdown(user_input))