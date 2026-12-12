"""Main program for the Theatre Show Pagination System."""

from theatre import load_shows
from pages import PAGE_SIZE, display_page, get_total_pages, step_page


def prompt_page_number(total_pages):
    """Ask the user for a valid page number."""
    raw_value = input(f"Enter page number (1 to {total_pages}): ").strip()
    try:
        target_page = int(raw_value)
    except ValueError:
        print("Invalid input. Please enter a whole number for the page.")
        return None

    if target_page < 1 or target_page > total_pages:
        print(f"Out of range. Page must be between 1 and {total_pages}.")
        return None
    return target_page


def run_menu():
    """Run the interactive theatre show pagination menu."""
    shows = load_shows()
    total_pages = get_total_pages(len(shows), PAGE_SIZE)
    current_page = 1 if total_pages else 0

    while True:
        if total_pages:
            display_page(shows, current_page, PAGE_SIZE)
        else:
            print("\nNo show records available to display.")

        print("\nOptions:")
        print("1. Next page")
        print("2. Previous page")
        print("3. Jump to a specific page")
        print("4. Reload show list")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            current_page, notice = step_page(current_page, total_pages, "next")
            if notice:
                print(notice)
        elif choice == "2":
            current_page, notice = step_page(current_page, total_pages, "prev")
            if notice:
                print(notice)
        elif choice == "3":
            if total_pages == 0:
                print("Cannot jump to a page because no shows are available.")
                continue
            target = prompt_page_number(total_pages)
            if target is not None:
                current_page = target
        elif choice == "4":
            # Reload the records from theatre.py without requiring an external file.
            shows = load_shows()
            total_pages = get_total_pages(len(shows), PAGE_SIZE)
            current_page = min(max(current_page, 1), total_pages) if total_pages else 0
            print("Show list reloaded successfully.")
        elif choice == "5":
            print("Exiting theatre show viewer. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number between 1 and 5.")


def main():
    try:
        run_menu()
    except (EOFError, KeyboardInterrupt):
        print("\nApplication closed safely. Goodbye!")


if __name__ == "__main__":
    main()
