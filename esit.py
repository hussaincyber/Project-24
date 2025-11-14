import sys

def main():
    print("Starting program...")
    user_input = input("Enter 'quit' to exit: ")

    if user_input.lower() == 'quit':
        print("Exiting with status 0 (Success).")
        sys.exit(0) 
    print("Continuing with program logic...")

if __name__ == "__main__":
    main()