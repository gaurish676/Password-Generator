#!/usr/bin/env python3
"""
Secure Password Generator
Generates strong passwords with customizable options
"""

import random
import string
import secrets

def generate_password(length=12, use_uppercase=True, use_lowercase=True, 
                     use_numbers=True, use_symbols=True, exclude_similar=False):
    """
    Generate a secure password with customizable options.
    
    Args:
        length: Password length (default: 12)
        use_uppercase: Include uppercase letters (default: True)
        use_lowercase: Include lowercase letters (default: True)
        use_numbers: Include numbers (default: True)
        use_symbols: Include symbols (default: True)
        exclude_similar: Exclude similar characters like O/0, l/1 (default: False)
    
    Returns:
        str: Generated password
    """
    
    # Build character pool
    characters = ""
    
    if use_lowercase:
        chars = string.ascii_lowercase
        if exclude_similar:
            chars = chars.replace('l', '').replace('o', '')
        characters += chars
    
    if use_uppercase:
        chars = string.ascii_uppercase
        if exclude_similar:
            chars = chars.replace('I', '').replace('O', '')
        characters += chars
    
    if use_numbers:
        chars = string.digits
        if exclude_similar:
            chars = chars.replace('0', '').replace('1', '')
        characters += chars
    
    if use_symbols:
        characters += string.punctuation
    
    if not characters:
        raise ValueError("At least one character type must be selected!")
    
    # Generate password using secrets (cryptographically secure)
    password = ''.join(secrets.choice(characters) for _ in range(length))
    
    return password


def main():
    """Interactive password generator"""
    print("=" * 50)
    print("🔐 Secure Password Generator")
    print("=" * 50)
    
    try:
        # Get user input
        length = int(input("\nPassword length (default 12): ") or "12")
        
        print("\nInclude:")
        uppercase = input("  Uppercase letters? (Y/n): ").lower() != 'n'
        lowercase = input("  Lowercase letters? (Y/n): ").lower() != 'n'
        numbers = input("  Numbers? (Y/n): ").lower() != 'n'
        symbols = input("  Symbols? (Y/n): ").lower() != 'n'
        exclude = input("  Exclude similar chars (O/0, l/1)? (y/N): ").lower() == 'y'
        
        # Generate password
        password = generate_password(
            length=length,
            use_uppercase=uppercase,
            use_lowercase=lowercase,
            use_numbers=numbers,
            use_symbols=symbols,
            exclude_similar=exclude
        )
        
        # Display result
        print("\n" + "=" * 50)
        print("🎉 Generated Password:")
        print("=" * 50)
        print(f"\n{password}\n")
        print(f"Length: {len(password)} characters")
        print("=" * 50)
        
        # Generate more?
        again = input("\nGenerate another? (y/N): ").lower()
        if again == 'y':
            print()
            main()
    
    except KeyboardInterrupt:
        print("\n\nExiting... Goodbye! 👋")
    except ValueError as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main()
