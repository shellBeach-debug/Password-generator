import random
import string

length = 0
charlist = []
special_characters = string.punctuation #get all special characters

def pw_build(length):
    
    for i in range(length):

        x = random.randint(1, 4)

        if x < 3:   #adds a random lower or upper case letter to the list
            random_letter = random.choice(string.ascii_letters) 
            charlist.append(random_letter)
        if x == 3: #adds a random number to the list
            random_number = random.randint(0, 9)
            a = str(random_number)
            charlist.append(a)
        if x == 4:  #adds a special character to the list
            random_special = random.choice(special_characters)
            charlist.append(random_special)
    password = ''.join(charlist)
    print(password)
    
def main():

    length = input("Type in the number of characters you would like in your password: ")
    length = int(length) 
    pw_build(length)


main()
