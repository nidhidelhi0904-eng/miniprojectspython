import requests
import os
from datetime import datetime

API_URL = "https://en.wikipedia.org/w/api.php"
HISTORY_FILE = "research_history.txt"

session = requests.Session()
session.headers.update({
    "User-Agent": "WikipediaResearcher/1.0 Python student mini project"
})


def search_wikipedia():
    topic = input("\nEnter topic to research: ").strip()

    if not topic:
        print("Topic cannot be empty.")
        input("\nPress Enter to continue...")
        return

    parameters = {
        "action": "query",
        "format": "json",
        "list": "search",
        "srsearch": topic,
        "srlimit": 5
    }

    try:
        response = session.get(API_URL, params=parameters, timeout=15)
        response.raise_for_status()

        data = response.json()
        results = data.get("query", {}).get("search", [])

        if not results:
            print("No Wikipedia articles found.")
            input("\nPress Enter to continue...")
            return

        print("\nSEARCH RESULTS")
        print("-" * 60)

        for number, result in enumerate(results, 1):
            print(f"{number}. {result['title']}")

        print("-" * 60)

        choice = input("Enter article number: ")

        if not choice.isdigit():
            print("Invalid choice.")
            input("\nPress Enter to continue...")
            return

        choice = int(choice)

        if choice < 1 or choice > len(results):
            print("Invalid article number.")
            input("\nPress Enter to continue...")
            return

        get_article(results[choice - 1]["title"])

    except requests.exceptions.RequestException as error:
        print("\nUnable to connect to Wikipedia.")
        print("Error:", error)

        input("\nPress Enter to continue...")

    except ValueError:
        print("\nWikipedia returned invalid data.")
        input("\nPress Enter to continue...")


def get_article(title):
    parameters = {
        "action": "query",
        "format": "json",
        "prop": "extracts|info",
        "exintro": True,
        "explaintext": True,
        "inprop": "url",
        "redirects": True,
        "titles": title
    }

    try:
        response = session.get(API_URL, params=parameters, timeout=15)
        response.raise_for_status()

        data = response.json()
        pages = data.get("query", {}).get("pages", {})

        if not pages:
            print("Article not found.")
            input("\nPress Enter to continue...")
            return

        page = list(pages.values())[0]

        if "missing" in page:
            print("Article not found.")
            input("\nPress Enter to continue...")
            return

        article_title = page.get("title", title)
        summary = page.get("extract", "No summary available.")
        page_url = page.get("fullurl", "")

        print("\n" + "=" * 70)
        print("WIKIPEDIA RESEARCH RESULT")
        print("=" * 70)

        print("\nTitle:", article_title)

        print("\nSUMMARY")
        print("-" * 70)
        print(summary)

        print("\nWord Count:", len(summary.split()))

        print("\nWikipedia URL:")
        print(page_url)

        print("=" * 70)

        save = input("\nSave this research? (y/n): ")

        if save.lower() == "y":
            save_research(article_title, summary, page_url)

        input("\nPress Enter to continue...")

    except requests.exceptions.RequestException as error:
        print("\nUnable to retrieve article.")
        print("Error:", error)

        input("\nPress Enter to continue...")

    except ValueError:
        print("\nWikipedia returned invalid data.")
        input("\nPress Enter to continue...")


def save_research(title, summary, url):
    try:
        with open(HISTORY_FILE, "a", encoding="utf-8") as file:
            file.write("\n" + "=" * 70 + "\n")
            file.write("RESEARCH DATE: " + datetime.now().strftime("%d-%m-%Y %H:%M") + "\n")
            file.write("TITLE: " + title + "\n")
            file.write("URL: " + url + "\n")
            file.write("\nSUMMARY:\n")
            file.write(summary + "\n")
            file.write("=" * 70 + "\n")

        print("Research saved successfully.")

    except OSError as error:
        print("Unable to save research.")
        print("Error:", error)


def view_history():
    if not os.path.exists(HISTORY_FILE):
        print("\nNo saved research found.")
        input("\nPress Enter to continue...")
        return

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            content = file.read()

        print("\nSAVED RESEARCH")
        print("=" * 70)
        print(content)

    except OSError as error:
        print("Unable to read research history.")
        print("Error:", error)

    input("\nPress Enter to continue...")


while True:
    print("\n========================================")
    print("       WIKIPEDIA RESEARCHER")
    print("========================================")
    print("1. Search Wikipedia")
    print("2. View Saved Research")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        search_wikipedia()

    elif choice == "2":
        view_history()

    elif choice == "3":
        print("\nThank you for using Wikipedia Researcher.")
        break

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")