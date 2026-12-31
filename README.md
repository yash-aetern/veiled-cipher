# Veiled Cipher

A Python-based command-line application that encrypts and decrypts text using a randomized character-substitution technique. It uses a numeric key to generate a reproducible character mapping, allowing messages to be securely transformed and restored using the same key.

## Features

- **Text Encryption:** Converts plain text into cipher text using a shuffled character mapping.
- **Text Decryption:** Reverses the encryption process using the original key.
- **Key-Based Mapping:** Generates a consistent substitution mapping from a user-provided numeric key.
- **Interactive Interface:** Offers a simple menu for encryption, decryption and exiting the program.

## How It Works

Veiled Cipher starts with a predefined set of characters, including letters, digits, spaces and punctuation. A numeric key is used to seed Python's random number generator, which shuffles the character set to create a substitution mapping.

During encryption, each character is replaced by its corresponding character in the shuffled mapping. Decryption reverses this process using the same key.

## Getting Started

**Requirements:** Python 3.x

**Run the program:**

```bash
python main.py
```

Choose between encryption and decryption, enter your message and provide the numeric key. Keep the key unchanged to decrypt the encrypted message later.

## Technologies Used
- Python
- `random` module
- `string` module

> **Note:** This is an educational project demonstrating basic encryption concepts. It is not intended for protecting sensitive information or real-world secure communication.