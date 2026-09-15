import requests
import webbrowser

url = "https://openlibrary.org/search.json"

while True:
    print("\nBOOK SEARCH AND INFORMATION SYSTEM")
    print("----------------------------------")

    search = input("Enter book title or author: ").strip()

    if search == "":
        print("Please enter something to search.")
        continue

    params = {"q": search, "limit": 20}

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code != 200:
            print("Unable to get book information.")
            continue

        data = response.json()

        books = [book for book in data.get("docs", []) if "eng" in book.get("language", [])][:5]

        if len(books) == 0:
            print("No English books found.")
            continue

        print("\nBooks Found:")

        for i, book in enumerate(books, 1):
            title = book.get("title", "No title")
            authors = ", ".join(book.get("author_name", ["Unknown author"]))
            print(f"{i}. {title} - {authors}")

        choice = input("\nEnter book number for details: ")

        if not choice.isdigit() or int(choice) < 1 or int(choice) > len(books):
            print("Invalid choice.")
            continue

        book = books[int(choice) - 1]

        title = book.get("title", "Not available")
        authors = ", ".join(book.get("author_name", ["Not available"]))
        year = book.get("first_publish_year", "Not available")
        editions = book.get("edition_count", "Not available")
        subjects = ", ".join(book.get("subject", [])[:5])
        book_key = book.get("key", "")

        print("\nBOOK DETAILS")
        print("------------")
        print("Title:", title)
        print("Author:", authors)
        print("First Published:", year)
        print("Number of Editions:", editions)
        print("Subjects:", subjects if subjects else "Not available")

        if book_key:
            link = "https://openlibrary.org" + book_key
            print("Book Link:", link)

            open_book = input("\nOpen book page in browser? (y/n): ")

            if open_book.lower() == "y":
                webbrowser.open(link)

    except requests.exceptions.RequestException:
        print("Could not connect to Open Library.")

    again = input("\nSearch another book? (y/n): ")

    if again.lower() != "y":
        print("\nThank you for using Book Search System.")
        break