"""
Caesar Cipher Tool
------------------
Encrypts and decrypts text using the Caesar cipher — a substitution
cipher where each letter is shifted by a fixed number of positions
in the alphabet. Supports brute-force decryption for unknown shifts.
"""


def caesar_encrypt(text: str, shift: int) -> str:
    """
    Encrypt plaintext using a Caesar cipher.

    Args:
        text (str): The message to encrypt.
        shift (int): Number of positions to shift each letter.

    Returns:
        str: The encrypted ciphertext.
    """
    shift = shift % 26
    result = []

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)

    return ''.join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    """
    Decrypt ciphertext encrypted with a Caesar cipher.

    Args:
        text (str): The encrypted message.
        shift (int): The shift value used during encryption.

    Returns:
        str: The decrypted plaintext.
    """
    return caesar_encrypt(text, -shift)


def brute_force(text: str) -> list:
    """
    Attempt all 25 possible Caesar cipher shifts.

    Args:
        text (str): The ciphertext to crack.

    Returns:
        list: All 25 possible decryptions as (shift, plaintext) tuples.
    """
    results = []
    for shift in range(1, 26):
        results.append((shift, caesar_decrypt(text, shift)))
    return results


def run():
    """Run the Caesar Cipher Tool interactively."""
    print("\n" + "=" * 50)
    print("          CAESAR CIPHER TOOL")
    print("=" * 50)

    while True:
        print("\nOptions:")
        print("  1. Encrypt a message")
        print("  2. Decrypt a message")
        print("  3. Brute-force decrypt (unknown shift)")
        print("  q. Return to main menu")

        choice = input("\nSelect an option: ").strip().lower()

        if choice == 'q':
            print("Returning to main menu...\n")
            break

        elif choice == '1':
            text = input("\nEnter message to encrypt: ").strip()
            if not text:
                print("Please enter a message.")
                continue
            try:
                shift = int(input("Enter shift value (1-25): ").strip())
                if not 1 <= shift <= 25:
                    print("Shift must be between 1 and 25.")
                    continue
            except ValueError:
                print("Invalid shift. Please enter a whole number.")
                continue

            encrypted = caesar_encrypt(text, shift)
            print(f"\n  Original  : {text}")
            print(f"  Shift     : {shift}")
            print(f"  Encrypted : {encrypted}")

        elif choice == '2':
            text = input("\nEnter message to decrypt: ").strip()
            if not text:
                print("Please enter a message.")
                continue
            try:
                shift = int(input("Enter shift value used for encryption (1-25): ").strip())
                if not 1 <= shift <= 25:
                    print("Shift must be between 1 and 25.")
                    continue
            except ValueError:
                print("Invalid shift. Please enter a whole number.")
                continue

            decrypted = caesar_decrypt(text, shift)
            print(f"\n  Encrypted : {text}")
            print(f"  Shift     : {shift}")
            print(f"  Decrypted : {decrypted}")

        elif choice == '3':
            text = input("\nEnter ciphertext to brute-force: ").strip()
            if not text:
                print("Please enter a message.")
                continue

            results = brute_force(text)
            print(f"\n  All possible decryptions for: '{text}'\n")
            print(f"  {'Shift':<8} {'Result'}")
            print(f"  {'-' * 40}")
            for shift, plaintext in results:
                print(f"  {shift:<8} {plaintext}")

        else:
            print("Invalid option. Please choose 1, 2, 3, or q.")
