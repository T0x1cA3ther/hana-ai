from core import memory_handler
def main():
    print("Hana environment initialized.")
    memory_handler.delete_row(1)
    while True:
        user = input("> ")
        if user.lower() in {"exit", "quit", "end"}:
            print("Ending session.")
            break

        timestamp = input("Enter time: ")
        user_input = input("User input: ")
        hana_response = input("Hana response: ")
        memory_handler.insert_data(timestamp, user_input, hana_response)
        print("Echo:", user)

if __name__ == "__main__":
    main()
