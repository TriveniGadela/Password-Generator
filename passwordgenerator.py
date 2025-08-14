# cook your dish here
import random

letters = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z',
           'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers = ['1','2','3','4','5','6','7','8','9','0']
symbols = ['!','@','^','&','*',':','%','#']

print("Welcome")
n_letters = int(input("How many letters: "))
n_numbers = int(input("How many numbers: "))
n_symbols = int(input("How many symbols: "))

password = ""

for i in range(1, n_letters + 1):
    c = random.choice(letters)
    password += c

for i in range(1, n_numbers + 1):
    c = random.choice(numbers)
    password += c

for i in range(1, n_symbols + 1):
    c = random.choice(symbols)
    password += c

print(password)
