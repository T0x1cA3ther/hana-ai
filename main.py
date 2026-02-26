from core import memory_handler
def main():
    print("Hana environment initialized.")
    while True:
        user = input("> ")
        if user.lower() in {"exit", "quit", "end"}:
            print("Ending session.")
            break
        print("Echo:", user)

if __name__ == "__main__":
    main()
