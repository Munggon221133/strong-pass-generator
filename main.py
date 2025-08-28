import random
import string
import secrets

def generate_strong_password(length=24):
    """
    Generate a strong password with mixed case letters, digits, and optional symbols.
    
    Args:
        length (int): Length of the password (default: 24)
    
    Returns:
        str: Generated strong password
    """
    # Define character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    
    # Combine all characters (excluding symbols for readability like your example)
    all_chars = lowercase + uppercase + digits
    
    # Use secrets module for cryptographically secure random generation
    password = ''.join(secrets.choice(all_chars) for _ in range(length))
    
    return password

def generate_strong_password_with_requirements(length=24):
    """
    Generate a strong password ensuring at least one character from each type.
    
    Args:
        length (int): Length of the password (default: 24)
    
    Returns:
        str: Generated strong password
    """
    if length < 3:
        raise ValueError("Password length must be at least 3")
    
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    
    # Ensure at least one character from each category
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase), 
        secrets.choice(digits)
    ]
    
    # Fill the rest randomly
    all_chars = lowercase + uppercase + digits
    for _ in range(length - 3):
        password.append(secrets.choice(all_chars))
    
    # Shuffle to avoid predictable patterns
    secrets.SystemRandom().shuffle(password)
    
    return ''.join(password)

def generate_multiple_passwords(count=5, length=24):
    """
    Generate multiple strong passwords.
    
    Args:
        count (int): Number of passwords to generate
        length (int): Length of each password
    
    Returns:
        list: List of generated passwords
    """
    return [generate_strong_password_with_requirements(length) for _ in range(count)]

# Example usage
if __name__ == "__main__":
    print("Strong Password Generator")
    print("=" * 40)
    
    # Generate a single password (24 characters like your example)
    password = generate_strong_password_with_requirements(24)
    print(f"Generated password: {password}")
    
    print("\nMultiple password options:")
    passwords = generate_multiple_passwords(5, 24)
    for i, pwd in enumerate(passwords, 1):
        print(f"{i}. {pwd}")
    
    # Different lengths
    print(f"\nShort password (12 chars): {generate_strong_password_with_requirements(12)}")
    print(f"Long password (32 chars): {generate_strong_password_with_requirements(32)}")
    
    # Password strength info
    print("\nPassword characteristics:")
    sample_pwd = generate_strong_password_with_requirements(24)
    print(f"Sample: {sample_pwd}")
    print(f"Length: {len(sample_pwd)} characters")
    print(f"Contains uppercase: {any(c.isupper() for c in sample_pwd)}")
    print(f"Contains lowercase: {any(c.islower() for c in sample_pwd)}")
    print(f"Contains digits: {any(c.isdigit() for c in sample_pwd)}")