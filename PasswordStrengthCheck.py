#Password Strength Checker that Gives you a Result of Weak, Moderate, or Strong based off your the amount of Special Char, Numbers, or Upper Case Letters in your Password
import tkinter as tk
from tkinter import messagebox
import string

#Function that checks the password for Upper/Lower case letters, Special Characters, and Numbers
def check_password_strength(password):
    upper_case = any(c in string.ascii_uppercase for c in password)
    lower_case = any(c in string.ascii_lowercase for c in password)
    special = any(c in string.punctuation for c in password)
    digits = any(c in string.digits for c in password)

    length = len(password)
    score = 0

    if upper_case:
        score += 1
    if lower_case:
        score += 1
    if special:
        score += 1
    if digits:
        score += 1

    if length >= 8:
        score += 1
    if length >= 12:
        score += 1

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate" 
    else:
        strength = "Strong"
    
    return strength

#Function that Evaluates the password that you enter and will parse it through the Checker Function
def evaluate_password():
    pwd = password_entry.get()
    strength = check_password_strength(pwd)
    result_label.config(text=f"Password Strength: {strength}")

# GUI Setup with Tinker
root = tk.Tk()
root.title("Password Strength Checker")

tk.Label(root, text="Enter your password:").pack(pady=5)
password_entry = tk.Entry(root, show='*', width=30)
password_entry.pack(pady=10)

check_button = tk.Button(root, text="Check Strength", command=evaluate_password)
check_button.pack(pady=10)

result_label = tk.Label(root, text="")
result_label.pack(pady=5)

root.mainloop()