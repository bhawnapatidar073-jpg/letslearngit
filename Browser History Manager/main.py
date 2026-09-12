from browser import BrowserHistory

# Create Browser Object
browser = BrowserHistory()

while True:

    print("\n==============================")
    print("   Browser History Manager")
    print("==============================")
    print("1. Visit URL")
    print("2. Back")
    print("3. Forward")
    print("4. Show Current Page")
    print("5. Show History")
    print("6. Show Back Stack")
    print("7. Show Forward Stack")
    print("8. Delete URL")
    print("9. Clear History")
    print("10. Save History")
    print("11. Load History")
    print("12. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        url = input("Enter URL: ")
        browser.visit_url(url)

    elif choice == "2":

        browser.back()

    elif choice == "3":

        browser.forward()

    elif choice == "4":

        browser.show_current_page()

    elif choice == "5":

        browser.show_history()

    elif choice == "6":

        browser.show_back_stack()

    elif choice == "7":

        browser.show_forward_stack()

    elif choice == "8":

        url = input("Enter URL to Delete: ")
        browser.delete_url(url)

    elif choice == "9":

        browser.clear_history()

    elif choice == "10":

        browser.save_history()

    elif choice == "11":

        browser.load_history()

    elif choice == "12":

        print("\nThank You for Using Browser History Manager!")
        break

    else:

        print("\nInvalid Choice! Please Try Again.")