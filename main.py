"""
Cybersecurity Toolkit — Main Entry Point
-----------------------------------------
A command-line toolkit built in Python covering three core areas:
  1. Password Strength Analyser
  2. Port Scanner
  3. Caesar Cipher Encryption/Decryption Tool

Author  : Teo
Module  : Computing Portfolio Project
"""

import password_analyser
import port_scanner
import caesar_cipher


def display_banner():
    """Display the toolkit banner."""
    print("\n" + "=" * 50)
    print("       PYTHON CYBERSECURITY TOOLKIT")
    print("=" * 50)
    print("  A practical security toolkit for learning")
    print("  and demonstrating cybersecurity concepts.")
    print("=" * 50)


def display_menu():
    """Display the main menu options."""
    print("\nMain Menu:")
    print("  1. Password Strength Analyser")
    print("  2. Port Scanner")
    print("  3. Caesar Cipher Tool")
    print("  q. Quit")


def main():
    """Main loop for the Cybersecurity Toolkit."""
    display_banner()

    while True:
        display_menu()
        choice = input("\nSelect a tool: ").strip().lower()

        if choice == '1':
            password_analyser.run()

        elif choice == '2':
            port_scanner.run()

        elif choice == '3':
            caesar_cipher.run()

        elif choice == 'q':
            print("\nExiting the Cybersecurity Toolkit. Goodbye!\n")
            break

        else:
            print("Invalid option. Please choose 1, 2, 3, or q.")


if __name__ == "__main__":
    main()
