import random

print("-----------------------------")
print("Hey let's generate a password")

characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789abcdefghijklmnopqrstuvwxyz,{}_$!\)()"

passwordlength = int(input("How long you want your password to be: "))

newpassword = []
for i in range(passwordlength):
  newpassword.append(random.choice(characters))

finalpassword = ''.join(map(str, newpassword))

print("\n Here is your new password:", newpassword)