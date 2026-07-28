email = input("Enter your email address so i can hack it 😈😈:  ")
index = email.index("@")

username = email[:index]
domain = email[index + 1:]

print(f"Your username is: {username} and your domain is: {domain} , 😈" )