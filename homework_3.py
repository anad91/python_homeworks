#1. მოცემულია ტექსტი:
sentence = "Python is an interesting programming language"

#შეასრულეთ შემდეგი მოქმედებები:
#1. დაბეჭდეთ სტრინგის სრული სიგრძე.
#2. დაბეჭდეთ პირველი 10 სიმბოლო.
#3. დაბეჭდეთ ბოლო 10 სიმბოლო.
#4. შეცვალეთ interesting სიტყვით powerful.
#5. დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
#6. დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.

print("სტრინგის სრული სიგრძე:", len(sentence))
print("პირველი 10 სიმბოლო:", sentence[:10])
print("ბოლო 10 სიმბოლო:", sentence[-10:])
sentence = sentence.replace("interesting", "powerful")
print("შეცვლილი სიტყვით გვექნება:", sentence)
print("ტექსტი დიდი ასოებით:", sentence.upper())
print("ტექსტი პატარა ასოებით:", sentence.lower())

#2. შექმენით შემდეგი ცვლადები(შემოაყვანინეთ მომხმარებელს):
#- name
#- surname
#- age
#- city
#- favorite_language
#- hobby

# თქვენი ცვლადების გამოყენებით დაბეჭდეთ ქვემოთ მოცემული ფორმატის მსგავსი ტექსტი:
# ========== MY PROFILE ==========

# Name: Giorgi Beridze
# Age: 22
# City: Tbilisi
# Favorite programming language: Python
# Hobby: Reading books

# ================================

name = input("Enter your name: ")
surname = input("Enter your surname: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
favorite_language = input("Enter your favorite programming language: ")
hobby = input("Enter your hobby: ")

print("\n========== MY PROFILE ==========\n")
print(f"Name: {name} {surname}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favorite programming language: {favorite_language}")
print(f"Hobby: {hobby}")
print("\n================================\n")