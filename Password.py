import random

caratteri = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

lunghezza = int(input("Inserisci la lunghezza della password:"))

password = ""

for i in range(lunghezza):
    password += random.choice(caratteri)

print("La password generata è:", password)
