email = input("Enter your Email Id: ")   # Example: g@g.in

k = 0
j = 0
d = 0

if len(email) >= 6:
    if email[0].isalpha():
        if ("@" in email) and (email.count("@") == 1):
            if (email[-4] == ".") or (email[-3] == "."):
                for i in email:
                    if i.isspace():
                        k = 1
                    elif i.isalpha():
                        if i == i.upper():
                            j = 1
                    elif i.isdigit():
                        continue
                    elif i in ["_", ".", "@"]:
                        continue
                    else:
                        d = 1

                if k == 1 or j == 1 or d == 1:
                    print("Not a Valid Email Id")
                else:
                    print("Valid Email Id")
            else:
                print("Not a Valid Email Id")
        else:
            print("Not a Valid Email Id")
    else:
        print("Not a Valid Email Id")
else:
    print("Not a Valid Email Id")