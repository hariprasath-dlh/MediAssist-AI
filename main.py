from intents import get_intent_response
from voice import get_voice_input

def show_menu():
    """Displays the main menu options."""
    print("\n" + "="*40)
    print("Welcome to MediAssist AI")
    print("Voice & Chat Healthcare Assistant")
    print("="*40)
    print("1. Text Input")
    print("2. Voice Input")
    print("3. Exit")
    print("="*40)

def main():
    while True:
        show_menu()
        choice = input("Select an option (1/2/3): ").strip()
        
        if choice == '1':
            print("\n--- Text Mode ---")
            user_input = input("You: ").strip()
            
            if not user_input:
                print("Please enter a valid query.")
                continue
                
            response = get_intent_response(user_input)
            print(f"Bot: {response}")
            
        elif choice == '2':
            print("\n--- Voice Mode ---")
            
            # This handles both voice capture and the automatic text fallback seamlessly
            user_input = get_voice_input()
            
            if user_input:
                print(f"Input Received: \"{user_input}\"")
                response = get_intent_response(user_input)
                print(f"Bot: {response}")
            else:
                print("Input failed or was empty. Returning to menu...")
                
        elif choice == '3':
            print("\nThank you for using MediAssist AI. Goodbye!")
            break
            
        else:
            print("\nInvalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
