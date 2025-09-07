# Q1

import math
r = 0
h = 0
l = 0
p = math.pi
volume = 0
option = 1

print("*****************************************")
print("*Calculation of Volume for Solid Objects*")
print("*****************************************")
print("1. Cube")
print("2. Cylinder")
print("3. Sphere")
print("4. Exit")
print("************************************")

option = (int(input("Option:")))
while option == 1 or option == 2 or option == 3 or option == 4:
    if option == 1:
       r = float(input("Enter the radius of the Cube:"))
       h = float(input("Enter the height of the Cube:"))
       l =float(input("Enter the length of the Cube:"))
       volume = l * 3
    print("The volume of Cube", volume)

    if option == 2:
          r = float(input("Enter the radius of Cylinder:"))
          h = float(input("Enter the height of Cylinder:"))
          volume = p *2 * h
    print("The volume of Cylinder", volume)

    if option == 3:
            r = float(input("Enter the radius of Sphere:"))
            h = float(input("Enter the height of Sphere:"))
            volume = (4/3) * p * r * 3
    print("The volume of Sphere", volume)
    if option == 4:
                  print("Processing of Volumes completed")
    else:
         print("Invalid")

# Q2
sentence = str(input("Sentence:"))
for character in sentence:
    if character == " ":
        urlsentence = sentence.replace(__old=" ",__new= "%20")
    else:
        urlsentence = sentence
print("Original sentence:", sentence)
print("URL sentence:". urlsentence)

# Q3
character_count = 0

