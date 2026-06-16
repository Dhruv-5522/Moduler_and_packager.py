import datetime
import time
import math
import random
import uuid
from file_ops import save_to_file

def handle_datetime():
    while True:
        print("\nDatetime and Time Operations:")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates/times")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"\nCurrent Date and Time: {now}")
            save_to_file("project_output.txt", f"Current Date/Time Request: {now}")
            
        elif choice == "2":
            try:
                d1_str = input("Enter the first date (YYYY-MM-DD): ").strip()
                d2_str = input("Enter the second date (YYYY-MM-DD): ").strip()
                d1 = datetime.datetime.strptime(d1_str, "%Y-%m-%d")
                d2 = datetime.datetime.strptime(d2_str, "%Y-%m-%d")
                diff = abs((d2 - d1).days)
                print(f"Difference: {diff} days")
                save_to_file("project_output.txt", f"Date Diff between {d1_str} and {d2_str}: {diff} days")
            except ValueError:
                print("Invalid date format. Use YYYY-MM-DD.")
                
        elif choice == "3":
            try:
                date_str = input("Enter date (YYYY-MM-DD): ").strip()
                d = datetime.datetime.strptime(date_str, "%Y-%m-%d")
                formatted = d.strftime("%A, %B %d, %Y")
                print(f"Formatted Date: {formatted}")
            except ValueError:
                print("Invalid format.")
                
        elif choice == "4":
            input("Press Enter to START the stopwatch...")
            start_time = time.time()
            input("Press Enter to STOP the stopwatch...")
            end_time = time.time()
            elapsed = round(end_time - start_time, 2)
            print(f"Elapsed Time: {elapsed} seconds")
            save_to_file("project_output.txt", f"Stopwatch run: {elapsed}s")
            
        elif choice == "5":
            try:
                seconds = int(input("Enter seconds for countdown: "))
                print("Starting countdown...")
                for i in range(seconds, 0, -1):
                    print(f"{i}...", end="\r")
                    time.sleep(1)
                print("Time is up!")
            except ValueError:
                print("Please enter a valid integer.")
                
        elif choice == "6":
            break
        else:
            print("Invalid selection.")

def handle_math():
    while True:
        print("\nMathematical Operations:")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            try:
                num = int(input("Enter a number: "))
                if num < 0:
                    print("Factorial is not defined for negative numbers.")
                else:
                    res = math.factorial(num)
                    print(f"Factorial: {res}")
                    save_to_file("project_output.txt", f"Factorial of {num}: {res}")
            except ValueError:
                print("Invalid input.")
                
        elif choice == "2":
            try:
                p = float(input("Enter principal amount: "))
                r = float(input("Enter rate of interest (in %): "))
                t = float(input("Enter time (in years): "))
                amount = p * (pow((1 + r / 100), t))
                ci = round(amount - p, 2)
                print(f"Compound Interest: {ci}")
                print(f"Total Amount: {round(amount, 2)}")
                save_to_file("project_output.txt", f"CI for P:{p}, R:{r}, T:{t} = {ci}")
            except ValueError:
                print("Invalid data, numerical values only.")
                
        elif choice == "3":
            try:
                deg = float(input("Enter angle in degrees: "))
                rad = math.radians(deg)
                print(f"Sin({deg}): {round(math.sin(rad), 4)}")
                print(f"Cos({deg}): {round(math.cos(rad), 4)}")
                print(f"Tan({deg}): {round(math.tan(rad), 4)}")
            except ValueError:
                print("Invalid input.")
                
        elif choice == "4":
            print("1. Circle\n2. Rectangle")
            shape = input("Choose shape: ").strip()
            if shape == "1":
                r = float(input("Enter radius: "))
                print(f"Area: {round(math.pi * r * r, 2)}")
            elif shape == "2":
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
                print(f"Area: {round(l * w, 2)}")
                
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

def handle_random():
    while True:
        print("\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Back to Main Menu")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            start = int(input("Enter lower bound: "))
            end = int(input("Enter upper bound: "))
            print(f"Random Number: {random.randint(start, end)}")
            
        elif choice == "2":
            size = int(input("Enter list size: "))
            lst = [random.randint(1, 100) for _ in range(size)]
            print(f"Generated List: {lst}")
            
        elif choice == "3":
            try:
                length = int(input("Enter password length: "))
                chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
                pwd = "".join(random.choice(chars) for _ in range(length))
                print(f"Generated Password: {pwd}")
                save_to_file("project_output.txt", f"Password Generated of length {length}")
            except ValueError:
                print("Invalid entry.")
                
        elif choice == "4":
            otp = "".join(random.choice("0123456789") for _ in range(6))
            print(f"Generated OTP: {otp}")
            
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

def handle_uuid():
    print("\nGenerate Unique Identifiers:")
    uid = str(uuid.uuid4())
    print(f"Generated UUID: {uid}")
    save_to_file("project_output.txt", f"UUID Session created: {uid}")

def explore_modules():
    print("\nExplore Module Attributes:")
    print("1. datetime\n2. math\n3. random\n4. uuid")
    mod_choice = input("Select module to explore: ").strip()
    if mod_choice == "1":
        print(dir(datetime))
    elif mod_choice == "2":
        print(dir(math))
    elif mod_choice == "3":
        print(dir(random))
    elif mod_choice == "4":
        print(dir(uuid))
    else:
        print("Invalid selection.")

def main():
    while True:
        print("\n========================================")
        print("Welcome to Multi-Utility Toolkit")
        print("========================================")
        print("Choose an option:")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        print("========================================")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            handle_datetime()
        elif choice == "2":
            handle_math()
        elif choice == "3":
            handle_random()
        elif choice == "4":
            handle_uuid()
        elif choice == "5":
            print("\nFile Operations Menu:")
            data_to_save = input("Enter string data to append to 'project_output.txt': ")
            if save_to_file("project_output.txt", data_to_save):
                print("Data written successfully.")
            else:
                print("Error writing to file.")
        elif choice == "6":
            explore_modules()
        elif choice == "7":
            print("Exiting application. Goodbye.")
            break
        else:
            print("Invalid entry, please choose a number from 1 to 7.")

if __name__ == "__main__":
    main()