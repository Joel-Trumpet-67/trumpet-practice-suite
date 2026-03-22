from utils.display import print_header, print_menu_item, print_success, print_info, print_divider, print_error, print_banner, prompt 

from modules.logger import log_session, view_sessions  
from modules.quiz import run_quiz, view_scores
from modules.metronome import start_metronome

def main_menu():
    while True:
        print_banner()
        print_header("Main Menu")
        print_menu_item("1", "Log Practice Session")
        print_menu_item("2", "View Practice Sessions")
        print_menu_item("3", "Take Music Theory Quiz")
        print_menu_item("4", "View Quiz Scores")
        print_menu_item("5", "Run Metronome")
        print_menu_item("0", "Exit")
        print_divider()

        choice = prompt("Select an option")

        if choice == "1":
            log_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            run_quiz()
        elif choice == "4":
            view_scores()
        elif choice == "5":
            start_metronome()
        elif choice == "0":
            print_success("Goodbye! Keep practicing and making music!")
            break
        else:
            print_error("Invalid choice. Please select a valid option from the menu.")
        input("\n Press enter to return to the main menu...")

if __name__ == "__main__":
    main_menu()
