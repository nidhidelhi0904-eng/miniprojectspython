import requests
import customtkinter as ctk
import webbrowser
import nltk
from collections import Counter
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

API_KEY = "9c12c286952e4ba8841ce2d76fb691e8"
API_URL = "https://newsapi.org/v2/everything"

articles = []


def search_news():
    global articles

    query = search_entry.get().strip()

    if not query:
        result_box.delete("1.0", "end")
        result_box.insert("end", "Please enter a topic to search.")
        return

    params = {"q": query, "apiKey": API_KEY, "language": "en", "sortBy": "publishedAt", "pageSize": 5}

    try:
        response = requests.get(API_URL, params=params, timeout=10)
        data = response.json()

        if data.get("status") != "ok":
            result_box.delete("1.0", "end")
            result_box.insert("end", "API Error: " + data.get("message", "Unknown error"))
            return

        articles = data.get("articles", [])
        result_box.delete("1.0", "end")

        if not articles:
            result_box.insert("end", "No articles found.")
            return

        for i, article in enumerate(articles):
            title = article.get("title", "No title")
            source = article.get("source", {}).get("name", "Unknown")
            description = article.get("description", "No description available.")

            result_box.insert("end", f"\n{'=' * 70}\n")
            result_box.insert("end", f"{i + 1}. {title}\n\n")
            result_box.insert("end", f"Source: {source}\n\n")
            result_box.insert("end", f"{description}\n\n")

    except Exception as e:
        result_box.delete("1.0", "end")
        result_box.insert("end", f"Error: {e}")


def summarize_news():
    text = result_box.get("1.0", "end").strip()

    if not text:
        return

    sentences = sent_tokenize(text)

    if len(sentences) <= 3:
        summary = text
    else:
        words = word_tokenize(text.lower())
        stop_words = set(stopwords.words("english"))
        words = [w for w in words if w.isalpha() and w not in stop_words]
        frequency = Counter(words)

        scores = {}

        for sentence in sentences:
            scores[sentence] = sum(frequency[word] for word in word_tokenize(sentence.lower()))

        best = sorted(scores, key=scores.get, reverse=True)[:3]
        summary = " ".join([s for s in sentences if s in best])

    words = word_tokenize(text.lower())
    stop_words = set(stopwords.words("english"))
    words = [w for w in words if w.isalpha() and w not in stop_words and len(w) > 3]

    keywords = [word for word, count in Counter(words).most_common(8)]

    result_box.delete("1.0", "end")
    result_box.insert("end", "🤖 ARTICLE SUMMARY\n\n")
    result_box.insert("end", summary)
    result_box.insert("end", "\n\n\n🔑 IMPORTANT KEYWORDS\n\n")
    result_box.insert("end", ", ".join(keywords))


def open_article():
    if not articles:
        return

    url = articles[0].get("url")

    if url:
        webbrowser.open(url)


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("News Research & Article Summarizer")
app.geometry("950x700")

title = ctk.CTkLabel(app, text="📰 News Research & Article Summarizer", font=("Arial", 26, "bold"))
title.pack(pady=20)

search_entry = ctk.CTkEntry(app, width=600, height=40, placeholder_text="Enter topic, e.g. Artificial Intelligence")
search_entry.pack(pady=10)

button_frame = ctk.CTkFrame(app, fg_color="transparent")
button_frame.pack(pady=10)

ctk.CTkButton(button_frame, text="🔎 Search News", command=search_news).pack(side="left", padx=5)
ctk.CTkButton(button_frame, text="🤖 Summarize", command=summarize_news).pack(side="left", padx=5)
ctk.CTkButton(button_frame, text="🌐 Open Article", command=open_article).pack(side="left", padx=5)

result_box = ctk.CTkTextbox(app, width=850, height=500, font=("Arial", 14))
result_box.pack(padx=20, pady=15, fill="both", expand=True)

app.mainloop()