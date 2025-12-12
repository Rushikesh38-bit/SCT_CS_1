import argparse
import sys

def caesar_cipher(text, shift, mode='encrypt'):
    """
    Performs Caesar Cipher encryption or decryption.
    """
    result = ""
    
    # Adjust shift for decryption
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        if char.isalpha():
            # Determine ASCII offset (65 for 'A', 97 for 'a')
            start = 65 if char.isupper() else 97
            
            # Apply shift with modulo 26 to wrap around (z -> a)
            original_pos = ord(char) - start
            new_pos = (original_pos + shift) % 26
            result += chr(start + new_pos)
        else:
            # Keep non-alphabetic characters unchanged
            result += char
            
    return result

def interactive_mode():
    print("--- CaesarShield Interactive Mode ---")
    while True:
        choice = input("\nDo you want to (E)ncrypt or (D)ecrypt? (q to quit): ").lower()
        if choice == 'q':
            break
        if choice not in ['e', 'd']:
            print("Invalid choice.")
            continue
            
        text = input("Enter message: ")
        try:
            shift = int(input("Enter shift value (1-25): "))
        except ValueError:
            print("Shift must be an integer.")
            continue

        mode = 'encrypt' if choice == 'e' else 'decrypt'
        output = caesar_cipher(text, shift, mode)
        print(f"\nResult: {output}")

def main():
    parser = argparse.ArgumentParser(description="CaesarShield: Text Encryption Tool")
    parser.add_argument("-m", "--message", help="The text to process")
    parser.add_argument("-s", "--shift", type=int, help="Shift value (integer)")
    parser.add_argument("-d", "--decrypt", action="store_true", help="Set mode to decrypt (default is encrypt)")

    args = parser.parse_args()

    # If arguments are provided, use CLI mode
    if args.message and args.shift is not None:
        mode = 'decrypt' if args.decrypt else 'encrypt'
        result = caesar_cipher(args.message, args.shift, mode)
        print(f"[{mode.upper()}] Output: {result}")
    else:
        # If no arguments, switch to interactive
        interactive_mode()

if __name__ == "__main__":
    main()
