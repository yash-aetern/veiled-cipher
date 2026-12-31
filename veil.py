import random
import string

chars = list(" " + string.ascii_letters + string.punctuation + string.digits)
key_map = chars.copy()


def choices():
    print("[1] for encryption")
    print("[2] for decryption")
    print("[q] to quit")
    choice = input("What's your choice : ").lower()
    while True:
        if choice == "1" or choice == "2" or choice == "q":
            return choice
        else:
            print("Enter your choice among given options !!")
            choice = input("What's your choice : ").lower()


def key():
    key_input = input("Enter the key for Communication : ")
    while True:
        if key_input.isdigit():
            return int(key_input)
        else:
            print("Enter key appropiately")
            key_input = input("Enter the key for Communication : ")


def encryption(plain_text):

    cipher_text = ""
    for letter in plain_text:
        index = chars.index(letter)
        cipher_text += key_map[index]
    return cipher_text


def decryption(cipher_text):

    plain_text = ""
    for letter in cipher_text:
        index = key_map.index(letter)
        plain_text += chars[index]
    return plain_text


#   MAIN EXECUTION
key_2 = key()
random.Random(key_2).shuffle(key_map)
while True:
    choice = choices()
    if choice == "1":
        plain_text = input("Enter the text you want to encrypt : ")
        print(f"\nOriginal message : {plain_text}")
        print(f"Encrypted text : {encryption(plain_text)}")
        print(f"key : {key_2}\n")
    elif choice == "2":
        cipher_text = input("Enter text to decrypt : ")
        print(f"\nCipher text : {cipher_text}")
        print(f"Decrypted message : {decryption(cipher_text)}")
        print(f"key : {key_2}\n")
    else:
        print("\n======= End of Convo =======\n")
        break
