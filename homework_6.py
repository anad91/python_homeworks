#1. შექმენით მთელი რიცხვების მინიმუმ 5 ელემენტიანი სია, გამოთვალეთ ყველა რიცხვის ჯამი და საშუალო, არ გამოიყენოთ ჩაშენებული ფუნქციები!

print("\nდავალება N1:")

list = [3, 7, 8, 11, 16]
print(f"მოცემული გვაქვს შემგდეგი მთელი რიცხვები: {list}")
sum = 0
for i in list:
    sum += i
average = sum / len(list)

print(f"მათი ჯამი არის: {sum}")
print(f"ხოლო ამ რიცხვების საშუალო არითმეტიკული არის: {average:g}\n")


#2. მოცემულია სია ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1], დაწერეთ ლოგიკა, როემლიც ამ ლისტში დატოვებს უნიკალურ
#ელემენტებს, ანუ არ განმეორდება ელემენტები. არ გამოიყენოთ set!

print("\nდავალება N2:")
list = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
print(f"სიაში გვაქვს შემგდეგი ელემენტები: {list}")
list2 = []
for i in list:
    if i not in list2:
        list2.append(i)
print(f"იგივე სია ამჯერად უნიკალური ელემენტებით: {list2}\n")

#3. დააგენერირეთ 20 ელემენტიანი რიცხვების სია, რომელიც შევსებული იქნება -50 დან 50-მდე შემთხვევითი რიცხვებით და შექმენით მეორე 
#სია, რომელიც პირველი სიიდან იქნება შევსებული მხოლოდ ლუწი რიცხვებით და დაბეჭდეთ ორივე სია.

print("\nდავალება N3:")
import random
list = []
for _ in range(20):
    list.append(random.randint(-50, 50))
print(f"პირველი სია შემთხვევითი რიცხვებით: {list}")
list2 = []
for i in list:
    if i % 2 == 0:
        list2.append(i)
print(f"მეორე სია მხოლოდ ლუწი რიცხვებით: {list2}\n")


# 4. მოცემულია სია:

# (სახელი, გვარი, ასაკი)

# persons = [
#     ('Kelly', 'Simpson', 26),
#     ('Erika', 'Stephens', 24),
#     ('Cheryl', 'Dunn', 30),
#     ('Amy', 'Larsen', 49),
#     ('Christine', 'Gordon', 23),
#     ('Monica', 'Huff', 38),
#     ('David', 'Nixon', 36),
#     ('Cindy', 'Escobar', 41),
#     ('Cindy', 'White', 33), 
#     ('Joel', 'Hall', 43),
#     ('Steven', 'Winters', 28),
#     ('Alex', 'Cole', 68),
#     ('Alex', 'Smith', 32),
#     ('Alex', 'White', 42),
#     ('Brittany', 'Thompson', 18),
#     ('Ernest', 'Young', 43),
#     ('Traci', 'Wells', 38),
#     ('Andrew', 'Flores', 61),
#     ('Christopher', 'Lewis', 29),
#     ('Kevin', 'Willis', 57),
#     ('Kayla', 'Lucas', 28),
#     ('Michelle', 'Rush', 43),
#     ('Thomas', 'Mason', 37)
# ]

# დაწერეთ უსასრულო ციკლი, რომელშიც მომხმარებელს ჰკითხავთ სახელს, თუ სახელი იქნება მოცემულ სიაში, შემდეგ ჰკითხეთ გვარი და გვარიც თუ იქნება,
# დაბეჭდეთ მისი ასაკი, ხოლო თუ არ იქნება სახელი დაბეჭდეთ რომ არ არის მოცემული სახელი, შესაბამისად გვარი აღარ ჰკითხოთ, ანალოგიურად
# მოიქეცით გვარის კითხვის შემთხვევაშიც. ციკლი უნდა გაჩერდეს იმ შემთხვევაში თუ მომხმარებელი შემოიყვანს სიტყვას "stop".

print("\nდავალება N4:")
persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33),
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]
while True:
    name = input("Please enter a name (enter 'stop' to exit): ")
    if name.lower() == "stop":
        break
    foundName = False
    for person in persons:
        if person[0].lower() == name.lower():
            foundName = True
            surname = input("Please enter a surname : ")
            if surname.lower() == "stop":
                break
            foundSurname = False
            for person in persons:
                if person[0].lower() == name.lower() and person[1].lower() == surname.lower():
                    foundSurname = True
                    print(f"{name} {surname} is {person[2]} years old.")
                    break
            if not foundSurname:
                print(f"{name} {surname} is not in the list.")
            break
    if not foundName:
        print(f"{name}'s name is not in the list.")


