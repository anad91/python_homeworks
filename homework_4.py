# 1. დაწერეთ პროგრამა რომელიც მომხმარებელს ჰკითხავს წონას(კგ) და სიმაღლეს(მ), შეყვანილი მონაცემების 
# საფუძველზე გამოითვლის BMI-ს(Body Mass Index). ფორმულა: წონა გაყოფილი სიმაღლის კვადრატზე
# თუ BMI ნაკლებია 19-ზე, გამოიტანეთ ინფო რომ ის არის underweight
# თუ BMI არის 19 და 25 შორის, გამოიტანეთ ინფო რომ ის არის normalweight
# თუ BMI მეტია 25-ზე, გამოიტანეთ ინფო რომ ის არის overweight


print("პირველი დავალება: BMI (Body Mass Index) კალკულატორი")
weight = float(input("შეიყვანეთ თქვენი წონა (კგ): "))
height = float(input("შეიყვანეთ თქვენი სიმაღლე (მ), მაგ. 1.75: "))

if weight <= 0: 
    print("\nწონა უნდა იყოს ნულისგან განსხვავებული დადებითი რიცხვი.")
elif height <= 0:
    print("\nსიმაღლე უნდა იყოს ნულისგან განსხვავებული დადებითი რიცხვი.")

else:
    bmi = weight / (height ** 2)

if bmi < 19:
    print("თქვენი BMI არის underweight")
elif 19 <= bmi <= 25:
    print("თქვენი BMI არის normalweight")
else:
    print("თქვენი BMI არის overweight")


# 2. დაწერეთ კალკულატორის პროგრამა, რომელიც მომხმარებელს შეეკითხება ორ რიცხვს და არითმეტიკულ ოპერატორს,
# შესაბამისი ოპერატორის საფუძველზე გამოითვლის ამ ორი რიცხვის შედეგს.
print("\nმეორე დავალება: კალკულატორი")
try:
    number1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
    number2 = float(input("შეიყვანეთ მეორე რიცხვი: "))
    operator = input("შეიყვანეთ შემდეგი არითმეტიკული ოპერატორებიდან ერთერთო (+, -, *, /): ")

    if operator == "+":
        result = number1 + number2
    elif operator == "-":
        result = number1 - number2
    elif operator == "*":
        result = number1 * number2
    elif operator == "/":
        if number2 != 0:
            result = number1 / number2
        else:
            result = "ნულზე გაყოფა შეუძლებელია."
    else:
        result = "შეყვანილი ოპერატორი არასწორია."
    print(f"შედეგი: {result:g}")
except ValueError:
    print("გთხოვთ შეიყვანოთ მხოლოდ მთელი რიცხვები.")    



# 3. დაწერეთ პროგრამა, რომელიც მომხმარებელს შეეკითხება 3 რიცხვს, ჯერ შეამოწმეთ ეს რიცხვები არ უდრიდეს ერთმანეთს,
# თუ რომელიმე ორი ერთმანეთს უდრის, დაპრინტეთ რომ შეიყვანოს განსხვავებული რიცხვები. თუ რიცხვები განსხვავებულია, 
# იპოვეთ ყველაზე დიდი რიცხვი. არ გამოიყენოთ max ფუნქცია!

print("\nმესამე დავალება: გთხოვთ შეიყვანოთ სამი განსხვავებული რიცხვი")
number1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
number2 = float(input("შეიყვანეთ მეორე რიცხვი: "))
number3 = float(input("შეიყვანეთ მესამე რიცხვი: "))
if number1 == number2 or number1 == number3 or number2 == number3:
    print("გთხოვთ შეიყვანოთ სამი განსხვავებული რიცხვი.")
else:
    if number1 > number2 and number1 > number3:
        biggest = number1
    elif number2 > number1 and number2 > number3:
        biggest = number2
    else:
        biggest = number3
    print(f"ყველაზე დიდი რიცხვი არის: {biggest:g}")
