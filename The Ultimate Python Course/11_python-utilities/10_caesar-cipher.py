

def encrypt(message, key):
    encrypted_message = "";
    for char in message:
        if(char.islower() or char.isupper()):
            #ord give ascii value and chr give character from ascii
            base = ord("A") if char.isupper() else ord("a"); #65 or 97
            shifted = (ord(char) + key - base ) % 26 + base;
            encrypted_message += chr(shifted);
        else:
            encrypted_message += char;
    
    return encrypted_message;


def decrypt(message, key):
    decrypted_message = encrypt(message, -key);
    return decrypted_message;



try:
    choise = input("Choose E from Encryption and D for Decryption: ").strip();
    
    if (choise.lower() == "e"):
        message = input("\nEnter your message: ").strip();
        key = int(input("\nEnter your key (1-25): ").strip());
        encrypted_message = encrypt(message, key);
        print("\nYour Encrypted Message: ", encrypted_message);
        
    elif (choise.lower() == "d"):
        message = input("\nEnter your message: ").strip();
        key = int(input("\nEnter your key (1-25): ").strip());
        decrypted_message = decrypt(message, key);
        print("\nYour Decrypted Message: ", decrypted_message);
        
    else:
        print("Invalid Choise!");
        
except ValueError:
    print("key must be a number between 1 to 25");

