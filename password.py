import random

characters = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

lenght = int(input("Şifrenizin uzunluğu ne kadar olacaktır : "))
password = ""

for i in range(lenght):
    selected = random.choice(characters)
    password += selected

print("Şifreniz : " , password)
