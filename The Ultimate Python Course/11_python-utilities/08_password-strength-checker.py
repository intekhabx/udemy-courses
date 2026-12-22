import string
import random

CAPITAL_LETTERS="ABCDEFGHIJKLMNOPQRSTUVWXYZ";
SMALL_LETTERS="abcdefghijklmnopqrstuvwxyz";
SPECIAL_CHARACTERS="~!@#$%^&*_-";
DIGITS="0123456789"


password = input("Enter your password: ");


def password_suggestor(length = 12):
    password = random.choice(CAPITAL_LETTERS);
    password += random.choice(SMALL_LETTERS);
    password += random.choice(SPECIAL_CHARACTERS);
    password += random.choice(DIGITS);
    
    for i in range(length - 4):
        password += random.choice(CAPITAL_LETTERS + SMALL_LETTERS + SPECIAL_CHARACTERS + DIGITS);
    
    return password;


issues = []

if (len(password) < 8):
    issues.append("Password too short (Minimum 8 character)");

if (not any(char.islower() for char in password)):
    issues.append("Lowercase letter is missing");

if (not any(char.isupper() for char in password)):
    issues.append("Uppercase letter is missing");

if (not any(char.isdigit() for char in password)):
    issues.append("Missing a digit");

# punctuation imported string module ka method hai jo special characters deta hai
if (not any(char in string.punctuation for char in password)):
    issues.append("Special Character is missing")


if (len(issues) > 1):
    print("Your password is weak");
    print("Issues in you password: ", issues);
    print("**Suggested Password**: ", password_suggestor());
else:
    print("Your password is strong");
