import random

print("Welcome to Numberland!")

print("\nChoose operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (×)")
print("4. Division (÷)")
op = input("Enter your choice (1-4): ")

print("Choose difficulty:")
print("1. Easy")
print("2. Medium")
print("3. Hard")
diff = input("Enter your choice (1-3): ")

score = 0

for i in range(5):  
    if diff == "1": 
        a = random.randint(1, 9)
        b = random.randint(1, 9)
    elif diff == "2": 
        a = random.randint(1, 99)
        b = random.randint(1, 9)
    else:  
        a = random.randint(10, 999)
        b = random.randint(2, 99)  

    
    if op == "4":
        b = random.randint(2, b)  
        a = b * random.randint(1, 10)  

    
    if op == "1":
        correct = a + b
        sign = "+"
    elif op == "2":
        correct = a - b
        sign = "-"
    elif op == "3":
        correct = a * b
        sign = "×"
    else:
        correct = a // b
        sign = "÷"

    shown = correct if random.choice([True, False]) else correct + random.choice([-2, -1, 1, 2])
    
    print(f"\n{i+1}. {a} {sign} {b} = {shown}")
    ans = input("Is this correct? (y/n): ").lower()

    if (ans == "y" and shown == correct) or (ans == "n" and shown != correct):
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The right answer was {correct}.")

print(f"\nGame Over! Your score: {score}/5")
