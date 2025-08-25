import hashlib
import sys

def calculate_hash(data, algorithm='sha256'):
    """Calculates the hash of given data using the specified algorithm."""
    try:
        # Create a new hash object from the algorithm name
        hasher = hashlib.new(algorithm)
        # Update the hash object with the data (which must be in bytes)
        hasher.update(data)
        # Return the hexadecimal representation of the hash
        return hasher.hexdigest()
    except ValueError:
        return f"Error: '{algorithm}' is not a supported hash algorithm."

def main():
    """Main function to run the program."""
    # --- Ask the user to choose an algorithm ---
    print("Choose a hash algorithm:")
    print("  [1] MD5")
    print("  [2] SHA-1")
    print("  [3] SHA-256 (Default)")
    print("  [4] SHA-512")
    algo_choice = input("Enter your choice (1-4): ")

    algo_map = {'1': 'md5', '2': 'sha1', '3': 'sha256', '4': 'sha512'}
    algorithm = algo_map.get(algo_choice)

    if not algorithm:
        print("Invalid choice. Exiting.")
        sys.exit()

    # --- Ask the user to choose the input type ---
    choice = input("Do you want to hash [1] Text or [2] File? Enter 1 or 2: ")

    hash_result = ""
    if choice == '1':
        user_text = input("Enter the text you want to hash: ")
        # Encode the text to bytes before hashing
        data_to_hash = user_text.encode('utf-8')
        hash_result = calculate_hash(data_to_hash, algorithm)
    elif choice == '2':
        user_file = input("Enter the path to the file you want to hash: ")
        try:
            # Read the file in binary mode
            with open(user_file, "rb") as f:
                data_to_hash = f.read()
            hash_result = calculate_hash(data_to_hash, algorithm)
        except FileNotFoundError:
            hash_result = "Error: File not found."
        except Exception as e:
            hash_result = f"Error: {e}"
    else:
        print("Invalid choice. Exiting.")
        sys.exit()

    print(f"\nThe {algorithm.upper()} hash is: {hash_result}")

if __name__ == "__main__":
    main()