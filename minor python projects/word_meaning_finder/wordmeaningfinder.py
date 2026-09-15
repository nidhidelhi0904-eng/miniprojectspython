import requests
import json
import os
from urllib.parse import quote
import customtkinter as ctk
from tkinter import messagebox


# ============================================================
# PROJECT 8 - WORD MEANING FINDER
# ============================================================

API_URL = "https://englishdictionaryapi.com/api/v1/words/"
HISTORY_FILE = "search_history.json"
CACHE_FILE = "word_cache.json"


# ============================================================
# APPEARANCE
# ============================================================

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


# ============================================================
# MAIN APPLICATION
# ============================================================

class WordMeaningFinder(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("📖 Word Meaning Finder")
        self.geometry("1100x750")
        self.minsize(900, 650)

        self.current_word = ""

        self.create_gui()

        self.update_history_display()


    # ========================================================
    # LOAD HISTORY
    # ========================================================

    def load_history(self):

        if not os.path.exists(HISTORY_FILE):
            return []

        try:

            with open(
                HISTORY_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            if isinstance(data, list):
                return data

        except (json.JSONDecodeError, OSError):
            pass

        return []


    # ========================================================
    # SAVE HISTORY
    # ========================================================

    def save_history(self, history):

        try:

            with open(
                HISTORY_FILE,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    history,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

        except OSError as error:

            messagebox.showerror(
                "Error",
                f"Could not save history:\n{error}"
            )


    # ========================================================
    # LOAD CACHE
    # ========================================================

    def load_cache(self):

        if not os.path.exists(CACHE_FILE):
            return {}

        try:

            with open(
                CACHE_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            if isinstance(data, dict):
                return data

        except (json.JSONDecodeError, OSError):
            pass

        return {}


    # ========================================================
    # SAVE CACHE
    # ========================================================

    def save_cache(self, cache):

        try:

            with open(
                CACHE_FILE,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    cache,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

        except OSError as error:

            messagebox.showerror(
                "Error",
                f"Could not save cache:\n{error}"
            )


    # ========================================================
    # CREATE GUI
    # ========================================================

    def create_gui(self):

        # ----------------------------------------------------
        # Main container
        # ----------------------------------------------------

        self.main_frame = ctk.CTkFrame(
            self,
            corner_radius=20
        )

        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=25
        )


        # ----------------------------------------------------
        # Header
        # ----------------------------------------------------

        self.logo_label = ctk.CTkLabel(
            self.main_frame,
            text="📖",
            font=ctk.CTkFont(size=48)
        )

        self.logo_label.pack(
            pady=(25, 0)
        )


        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="WORD MEANING FINDER",
            font=ctk.CTkFont(
                size=32,
                weight="bold"
            )
        )

        self.title_label.pack(
            pady=(5, 3)
        )


        self.subtitle_label = ctk.CTkLabel(
            self.main_frame,
            text="Learn • Explore • Improve your vocabulary",
            font=ctk.CTkFont(size=15)
        )

        self.subtitle_label.pack(
            pady=(0, 20)
        )


        # ----------------------------------------------------
        # Search area
        # ----------------------------------------------------

        self.search_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        self.search_frame.pack(
            fill="x",
            padx=60
        )


        self.word_entry = ctk.CTkEntry(
            self.search_frame,
            height=50,
            placeholder_text="🔍  Enter an English word...",
            font=ctk.CTkFont(size=17)
        )

        self.word_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        self.word_entry.bind(
            "<Return>",
            lambda event: self.search_word()
        )


        self.search_button = ctk.CTkButton(
            self.search_frame,
            text="🔍 SEARCH",
            width=150,
            height=50,
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            ),
            command=self.search_word
        )

        self.search_button.pack(
            side="right"
        )


        # ----------------------------------------------------
        # Status
        # ----------------------------------------------------

        self.status_label = ctk.CTkLabel(
            self.main_frame,
            text="Enter a word to begin your search.",
            font=ctk.CTkFont(size=13)
        )

        self.status_label.pack(
            pady=10
        )


        # ----------------------------------------------------
        # Content area
        # ----------------------------------------------------

        self.content_frame = ctk.CTkFrame(
            self.main_frame,
            corner_radius=15
        )

        self.content_frame.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=(5, 20)
        )


        # ----------------------------------------------------
        # Scrollable result area
        # ----------------------------------------------------

        self.result_frame = ctk.CTkScrollableFrame(
            self.content_frame,
            corner_radius=10
        )

        self.result_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )


        # ----------------------------------------------------
        # Initial message
        # ----------------------------------------------------

        self.show_welcome_message()


        # ----------------------------------------------------
        # Bottom buttons
        # ----------------------------------------------------

        self.bottom_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        self.bottom_frame.pack(
            pady=(0, 15)
        )


        self.history_button = ctk.CTkButton(
            self.bottom_frame,
            text="🕘 Search History",
            width=160,
            command=self.show_history
        )

        self.history_button.pack(
            side="left",
            padx=5
        )


        self.clear_history_button = ctk.CTkButton(
            self.bottom_frame,
            text="🗑️ Clear History",
            width=160,
            command=self.clear_history
        )

        self.clear_history_button.pack(
            side="left",
            padx=5
        )


        self.clear_cache_button = ctk.CTkButton(
            self.bottom_frame,
            text="🧹 Clear Cache",
            width=140,
            command=self.clear_cache
        )

        self.clear_cache_button.pack(
            side="left",
            padx=5
        )


    # ========================================================
    # WELCOME MESSAGE
    # ========================================================

    def show_welcome_message(self):

        self.clear_results()

        welcome = ctk.CTkLabel(
            self.result_frame,
            text=(
                "📚 Welcome to Word Meaning Finder!\n\n"
                "Enter an English word above to discover:\n\n"
                "📖 Definitions\n"
                "🏷️ Parts of Speech\n"
                "🔊 Pronunciation\n"
                "💬 Example Sentences\n"
                "🔗 Synonyms\n"
                "↔️ Antonyms\n"
                "📜 Etymology\n"
                "🔎 Related Words"
            ),
            font=ctk.CTkFont(size=17),
            justify="center"
        )

        welcome.pack(
            pady=80
        )


    # ========================================================
    # CLEAR RESULTS
    # ========================================================

    def clear_results(self):

        for widget in self.result_frame.winfo_children():
            widget.destroy()


    # ========================================================
    # SEARCH WORD
    # ========================================================

    def search_word(self):

        word = self.word_entry.get().strip().lower()

        if not word:

            messagebox.showwarning(
                "Input Required",
                "Please enter an English word."
            )

            return


        word = " ".join(word.split())


        if " " in word:

            messagebox.showwarning(
                "Invalid Input",
                "Please enter one English word at a time."
            )

            return


        self.current_word = word

        self.status_label.configure(
            text=f"🔎 Searching for '{word}'..."
        )

        self.search_button.configure(
            state="disabled",
            text="SEARCHING..."
        )

        self.update_idletasks()


        # ----------------------------------------------------
        # Check cache
        # ----------------------------------------------------

        cache = self.load_cache()

        if word in cache:

            data = cache[word]

            self.display_word_information(
                data,
                from_cache=True
            )

            self.add_to_history(
                word,
                "cache"
            )

            self.status_label.configure(
                text="⚡ Result loaded from local cache."
            )

            self.search_button.configure(
                state="normal",
                text="🔍 SEARCH"
            )

            return


        # ----------------------------------------------------
        # API request
        # ----------------------------------------------------

        try:

            encoded_word = quote(word)

            response = requests.get(
                API_URL + encoded_word,
                timeout=(5, 15),
                headers={
                    "User-Agent":
                    "WordMeaningFinder/1.0"
                }
            )


        except requests.exceptions.Timeout:

            self.show_error(
                "The dictionary server took too long to respond."
            )

            return


        except requests.exceptions.ConnectionError:

            self.show_error(
                "Could not connect to the dictionary API.\n\n"
                "Please check your internet connection."
            )

            return


        except requests.exceptions.RequestException as error:

            self.show_error(
                f"A network error occurred.\n\n{error}"
            )

            return


        # ----------------------------------------------------
        # Response status
        # ----------------------------------------------------

        if response.status_code == 404:

            self.show_error(
                f"No dictionary entry found for '{word}'.\n\n"
                "Please check the spelling and try again."
            )

            return


        if response.status_code == 429:

            self.show_error(
                "Too many requests were made.\n\n"
                "Please wait and try again later."
            )

            return


        if response.status_code != 200:

            self.show_error(
                f"API Error: HTTP {response.status_code}"
            )

            return


        # ----------------------------------------------------
        # JSON
        # ----------------------------------------------------

        try:

            data = response.json()

        except ValueError:

            self.show_error(
                "The API returned invalid data."
            )

            return


        # ----------------------------------------------------
        # Validate response
        # ----------------------------------------------------

        if not isinstance(data, dict):

            self.show_error(
                "Unexpected response from the dictionary API."
            )

            return


        if not data.get("word"):

            self.show_error(
                "No useful dictionary information was found."
            )

            return


        # ----------------------------------------------------
        # Save cache
        # ----------------------------------------------------

        cache[word] = data

        self.save_cache(cache)


        # ----------------------------------------------------
        # Display
        # ----------------------------------------------------

        self.display_word_information(
            data,
            from_cache=False
        )


        # ----------------------------------------------------
        # Save history
        # ----------------------------------------------------

        self.add_to_history(
            word,
            "API"
        )


        self.status_label.configure(
            text="✅ Word found successfully!"
        )

        self.search_button.configure(
            state="normal",
            text="🔍 SEARCH"
        )


    # ========================================================
    # DISPLAY WORD INFORMATION
    # ========================================================

    def display_word_information(
        self,
        data,
        from_cache=False
    ):

        self.clear_results()

        # ----------------------------------------------------
        # Word
        # ----------------------------------------------------

        word = data.get(
            "word",
            "Unknown"
        )

        word_label = ctk.CTkLabel(
            self.result_frame,
            text=word.capitalize(),
            font=ctk.CTkFont(
                size=40,
                weight="bold"
            )
        )

        word_label.pack(
            anchor="w",
            padx=20,
            pady=(20, 2)
        )


        # ----------------------------------------------------
        # Pronunciation
        # ----------------------------------------------------

        pronunciation = data.get(
            "pronunciation"
        )

        if pronunciation and isinstance(
            pronunciation,
            dict
        ):

            ipa = pronunciation.get("ipa")

            enpr = pronunciation.get("enpr")

            pronunciation_text = None

            if ipa:
                pronunciation_text = f"🔊 {ipa}"

            elif enpr:
                pronunciation_text = f"🔊 {enpr}"

            if pronunciation_text:

                pronunciation_label = ctk.CTkLabel(
                    self.result_frame,
                    text=pronunciation_text,
                    font=ctk.CTkFont(
                        size=17
                    )
                )

                pronunciation_label.pack(
                    anchor="w",
                    padx=22,
                    pady=(0, 15)
                )


        # ----------------------------------------------------
        # Etymology
        # ----------------------------------------------------

        etymology = data.get(
            "etymology"
        )

        if etymology:

            self.create_section(
                "📜 Etymology",
                etymology
            )


        # ----------------------------------------------------
        # Meanings
        # ----------------------------------------------------

        parts_of_speech = data.get(
            "partsOfSpeech",
            []
        )

        if parts_of_speech:

            heading = ctk.CTkLabel(
                self.result_frame,
                text="📚 MEANINGS",
                font=ctk.CTkFont(
                    size=23,
                    weight="bold"
                )
            )

            heading.pack(
                anchor="w",
                padx=20,
                pady=(15, 10)
            )


            for group in parts_of_speech:

                part_of_speech = group.get(
                    "partOfSpeech",
                    "Unknown"
                )


                card = ctk.CTkFrame(
                    self.result_frame,
                    corner_radius=12
                )

                card.pack(
                    fill="x",
                    padx=15,
                    pady=8
                )


                pos_label = ctk.CTkLabel(
                    card,
                    text=part_of_speech.upper(),
                    font=ctk.CTkFont(
                        size=14,
                        weight="bold"
                    )
                )

                pos_label.pack(
                    anchor="w",
                    padx=18,
                    pady=(15, 8)
                )


                senses = group.get(
                    "senses",
                    []
                )


                if not senses:

                    no_definition = ctk.CTkLabel(
                        card,
                        text="No definitions available.",
                        font=ctk.CTkFont(size=15)
                    )

                    no_definition.pack(
                        anchor="w",
                        padx=18,
                        pady=10
                    )

                    continue


                for number, sense in enumerate(
                    senses,
                    start=1
                ):

                    definition = sense.get(
                        "definition",
                        "No definition available."
                    )


                    definition_label = ctk.CTkLabel(
                        card,
                        text=f"{number}. {definition}",
                        font=ctk.CTkFont(size=15),
                        wraplength=850,
                        justify="left"
                    )

                    definition_label.pack(
                        anchor="w",
                        padx=18,
                        pady=(5, 5)
                    )


                    example = sense.get(
                        "example"
                    )


                    if example:

                        example_label = ctk.CTkLabel(
                            card,
                            text=f'💬 "{example}"',
                            font=ctk.CTkFont(
                                size=14,
                                slant="italic"
                            ),
                            wraplength=820,
                            justify="left"
                        )

                        example_label.pack(
                            anchor="w",
                            padx=35,
                            pady=(0, 10)
                        )


        # ----------------------------------------------------
        # Synonyms
        # ----------------------------------------------------

        synonyms = data.get(
            "synonyms",
            []
        )

        if synonyms:

            self.create_tags_section(
                "🔗 SYNONYMS",
                synonyms
            )


        # ----------------------------------------------------
        # Antonyms
        # ----------------------------------------------------

        antonyms = data.get(
            "antonyms",
            []
        )

        if antonyms:

            self.create_tags_section(
                "↔️ ANTONYMS",
                antonyms
            )


        # ----------------------------------------------------
        # Related Words
        # ----------------------------------------------------

        related = data.get(
            "related",
            []
        )

        if related:

            self.create_tags_section(
                "🔎 RELATED WORDS",
                related
            )


        # ----------------------------------------------------
        # Source
        # ----------------------------------------------------

        source_text = (
            "⚡ Loaded from local cache"
            if from_cache
            else
            "🌐 Retrieved from Dictionary API"
        )

        source_label = ctk.CTkLabel(
            self.result_frame,
            text=source_text,
            font=ctk.CTkFont(
                size=12
            )
        )

        source_label.pack(
            pady=25
        )


    # ========================================================
    # CREATE SECTION
    # ========================================================

    def create_section(
        self,
        title,
        text
    ):

        heading = ctk.CTkLabel(
            self.result_frame,
            text=title,
            font=ctk.CTkFont(
                size=21,
                weight="bold"
            )
        )

        heading.pack(
            anchor="w",
            padx=20,
            pady=(20, 8)
        )


        content = ctk.CTkLabel(
            self.result_frame,
            text=text,
            font=ctk.CTkFont(
                size=14
            ),
            wraplength=850,
            justify="left"
        )

        content.pack(
            anchor="w",
            padx=20,
            pady=(0, 10)
        )


    # ========================================================
    # CREATE TAG SECTION
    # ========================================================

    def create_tags_section(
        self,
        title,
        words
    ):

        heading = ctk.CTkLabel(
            self.result_frame,
            text=title,
            font=ctk.CTkFont(
                size=21,
                weight="bold"
            )
        )

        heading.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )


        tags_frame = ctk.CTkFrame(
            self.result_frame,
            fg_color="transparent"
        )

        tags_frame.pack(
            fill="x",
            padx=20
        )


        for word in words[:20]:

            tag = ctk.CTkLabel(
                tags_frame,
                text=f"  {word}  ",
                corner_radius=15,
                font=ctk.CTkFont(size=13)
            )

            tag.pack(
                side="left",
                padx=4,
                pady=4
            )


    # ========================================================
    # SHOW ERROR
    # ========================================================

    def show_error(self, message):

        self.clear_results()

        error_label = ctk.CTkLabel(
            self.result_frame,
            text=f"❌\n\n{message}",
            font=ctk.CTkFont(size=17),
            justify="center",
            wraplength=700
        )

        error_label.pack(
            pady=100
        )

        self.status_label.configure(
            text="❌ Search failed."
        )

        self.search_button.configure(
            state="normal",
            text="🔍 SEARCH"
        )


    # ========================================================
    # ADD TO HISTORY
    # ========================================================

    def add_to_history(
        self,
        word,
        source
    ):

        history = self.load_history()

        history.append({
            "word": word,
            "source": source
        })

        self.save_history(history)

        self.update_history_display()


    # ========================================================
    # UPDATE HISTORY
    # ========================================================

    def update_history_display(self):

        # This function keeps history data available
        # for the history window.

        self.history_data = self.load_history()


    # ========================================================
    # SHOW HISTORY
    # ========================================================

    def show_history(self):

        history = self.load_history()

        history_window = ctk.CTkToplevel(
            self
        )

        history_window.title(
            "🕘 Search History"
        )

        history_window.geometry(
            "500x600"
        )

        history_window.transient(
            self
        )


        title = ctk.CTkLabel(
            history_window,
            text="🕘 SEARCH HISTORY",
            font=ctk.CTkFont(
                size=25,
                weight="bold"
            )
        )

        title.pack(
            pady=(25, 15)
        )


        scroll_frame = ctk.CTkScrollableFrame(
            history_window,
            width=400,
            height=400
        )

        scroll_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )


        if not history:

            empty = ctk.CTkLabel(
                scroll_frame,
                text="No search history found.",
                font=ctk.CTkFont(size=16)
            )

            empty.pack(
                pady=100
            )

        else:

            for number, item in enumerate(
                reversed(history),
                start=1
            ):

                if isinstance(item, dict):

                    word = item.get(
                        "word",
                        "Unknown"
                    )

                    source = item.get(
                        "source",
                        "API"
                    )

                else:

                    word = str(item)
                    source = "API"


                item_frame = ctk.CTkFrame(
                    scroll_frame,
                    corner_radius=10
                )

                item_frame.pack(
                    fill="x",
                    pady=5
                )


                word_label = ctk.CTkLabel(
                    item_frame,
                    text=f"{number}. {word.capitalize()}",
                    font=ctk.CTkFont(
                        size=15,
                        weight="bold"
                    )
                )

                word_label.pack(
                    side="left",
                    padx=15,
                    pady=12
                )


                source_label = ctk.CTkLabel(
                    item_frame,
                    text=source,
                    font=ctk.CTkFont(size=12)
                )

                source_label.pack(
                    side="right",
                    padx=15
                )


        close_button = ctk.CTkButton(
            history_window,
            text="Close",
            width=150,
            command=history_window.destroy
        )

        close_button.pack(
            pady=20
        )


    # ========================================================
    # CLEAR HISTORY
    # ========================================================

    def clear_history(self):

        history = self.load_history()

        if not history:

            messagebox.showinfo(
                "History",
                "Search history is already empty."
            )

            return


        confirm = messagebox.askyesno(
            "Clear History",
            f"You have {len(history)} search(es).\n\n"
            "Are you sure you want to clear the history?"
        )


        if confirm:

            self.save_history([])

            self.update_history_display()

            messagebox.showinfo(
                "History",
                "✅ Search history cleared."
            )


    # ========================================================
    # CLEAR CACHE
    # ========================================================

    def clear_cache(self):

        cache = self.load_cache()

        if not cache:

            messagebox.showinfo(
                "Cache",
                "Word cache is already empty."
            )

            return


        confirm = messagebox.askyesno(
            "Clear Cache",
            f"There are {len(cache)} cached word(s).\n\n"
            "Clear cached dictionary data?"
        )


        if confirm:

            self.save_cache({})

            messagebox.showinfo(
                "Cache",
                "✅ Word cache cleared."
            )


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    app = WordMeaningFinder()

    app.mainloop()