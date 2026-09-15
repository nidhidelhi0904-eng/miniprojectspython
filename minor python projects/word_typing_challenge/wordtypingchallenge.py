import customtkinter as ctk
import random
import time
import json
import os


# ============================================================
# WORD TYPING CHALLENGE
# ============================================================

SCORE_FILE = "scores.json"


# ============================================================
# WORD LISTS
# ============================================================

EASY_WORDS = [
    "cat", "dog", "sun", "book", "tree",
    "milk", "ball", "fish", "home", "car",
    "pen", "red", "blue", "star", "door",
    "chair", "apple", "water", "school", "friend",
    "house", "green", "table", "phone", "paper",
    "music", "happy", "small", "large", "family",
    "garden", "flower", "river", "cloud", "rain",
    "road", "light", "night", "morning", "summer",
    "winter", "bread", "coffee", "fruit", "game",
    "mouse", "window", "computer", "teacher", "student",
    "class", "world", "city", "country", "animal",
    "bird", "horse", "water", "earth", "space",
    "story", "picture", "color", "school", "friend"
]


MEDIUM_WORDS = [
    "computer", "keyboard", "internet", "student",
    "python", "program", "science", "library",
    "country", "language", "holiday", "project",
    "software", "database", "network", "college",
    "learning", "practice", "technology", "website",
    "education", "research", "information", "system",
    "application", "developer", "keyboard", "monitor",
    "document", "security", "website", "digital",
    "communication", "knowledge", "experience",
    "environment", "important", "different",
    "possible", "solution", "problem", "question",
    "answer", "student", "assignment", "analysis",
    "creative", "design", "business", "science",
    "history", "language", "community", "development",
    "internet", "connection", "function", "variable",
    "database", "process", "memory", "storage"
]


HARD_WORDS = [
    "algorithm", "development", "programming",
    "information", "intelligence", "architecture",
    "communication", "implementation",
    "extraordinary", "responsibility",
    "configuration", "visualization",
    "authentication", "cybersecurity",
    "optimization", "documentation",
    "representation", "international",
    "transformation", "synchronization",
    "computational", "methodology",
    "infrastructure", "virtualization",
    "cryptography", "classification",
    "authentication", "authorization",
    "decentralization", "configuration",
    "interpretation", "administration",
    "compatibility", "accessibility",
    "functionality", "productivity",
    "architecture", "organization",
    "identification", "investigation",
    "communication", "collaboration",
    "introduction", "implementation",
    "experimentation", "mathematical",
    "probability", "visualization",
    "technological", "professional",
    "responsibility", "environmental",
    "international", "concentration",
    "determination", "sophisticated",
    "comprehensive", "extraordinary",
    "understanding", "independence"
]


# ============================================================
# APPLICATION
# ============================================================

class TypingChallenge(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("⌨️ Word Typing Challenge")
        self.geometry("900x700")
        self.minsize(750, 600)

        # ----------------------------------------------------
        # Game variables
        # ----------------------------------------------------

        self.difficulty = "Easy"

        self.time_limit = 30
        self.time_left = 30

        self.correct = 0
        self.wrong = 0
        self.total_words = 0

        self.current_word = ""

        self.game_running = False
        self.start_time = None

        self.best_score = self.load_best_score()

        # ----------------------------------------------------
        # Appearance
        # ----------------------------------------------------

        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")

        self.build_ui()

        self.update_stats()


    # ========================================================
    # LOAD BEST SCORE
    # ========================================================

    def load_best_score(self):

        if not os.path.exists(SCORE_FILE):
            return 0

        try:

            with open(
                SCORE_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            if isinstance(data, dict):
                return data.get("best_score", 0)

            return 0

        except (json.JSONDecodeError, OSError):

            return 0


    # ========================================================
    # SAVE BEST SCORE
    # ========================================================

    def save_best_score(self, score):

        try:

            with open(
                SCORE_FILE,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    {"best_score": score},
                    file,
                    indent=4
                )

        except OSError:

            pass


    # ========================================================
    # BUILD GUI
    # ========================================================

    def build_ui(self):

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

        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="⌨️ WORD TYPING CHALLENGE",
            font=ctk.CTkFont(
                size=30,
                weight="bold"
            )
        )

        self.title_label.pack(
            pady=(25, 5)
        )


        self.subtitle_label = ctk.CTkLabel(
            self.main_frame,
            text="Test your typing speed, accuracy and focus",
            font=ctk.CTkFont(size=15)
        )

        self.subtitle_label.pack(
            pady=(0, 20)
        )


        # ----------------------------------------------------
        # Difficulty
        # ----------------------------------------------------

        self.difficulty_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        self.difficulty_frame.pack(
            pady=5
        )


        self.difficulty_label = ctk.CTkLabel(
            self.difficulty_frame,
            text="Difficulty:",
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            )
        )

        self.difficulty_label.pack(
            side="left",
            padx=10
        )


        self.difficulty_menu = ctk.CTkOptionMenu(
            self.difficulty_frame,
            values=[
                "Easy",
                "Medium",
                "Hard"
            ],
            command=self.change_difficulty,
            width=150
        )

        self.difficulty_menu.set("Easy")

        self.difficulty_menu.pack(
            side="left",
            padx=10
        )


        # ----------------------------------------------------
        # Statistics
        # ----------------------------------------------------

        self.stats_frame = ctk.CTkFrame(
            self.main_frame,
            corner_radius=15
        )

        self.stats_frame.pack(
            fill="x",
            padx=40,
            pady=20
        )


        # Time

        self.time_title = ctk.CTkLabel(
            self.stats_frame,
            text="TIME",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        )

        self.time_title.grid(
            row=0,
            column=0,
            padx=45,
            pady=(15, 0)
        )


        self.time_label = ctk.CTkLabel(
            self.stats_frame,
            text="30",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        self.time_label.grid(
            row=1,
            column=0,
            padx=45,
            pady=(0, 15)
        )


        # Correct

        self.correct_title = ctk.CTkLabel(
            self.stats_frame,
            text="CORRECT",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        )

        self.correct_title.grid(
            row=0,
            column=1,
            padx=45,
            pady=(15, 0)
        )


        self.correct_label = ctk.CTkLabel(
            self.stats_frame,
            text="0",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        self.correct_label.grid(
            row=1,
            column=1,
            padx=45,
            pady=(0, 15)
        )


        # Wrong

        self.wrong_title = ctk.CTkLabel(
            self.stats_frame,
            text="WRONG",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        )

        self.wrong_title.grid(
            row=0,
            column=2,
            padx=45,
            pady=(15, 0)
        )


        self.wrong_label = ctk.CTkLabel(
            self.stats_frame,
            text="0",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        self.wrong_label.grid(
            row=1,
            column=2,
            padx=45,
            pady=(0, 15)
        )


        # Accuracy

        self.accuracy_title = ctk.CTkLabel(
            self.stats_frame,
            text="ACCURACY",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            )
        )

        self.accuracy_title.grid(
            row=0,
            column=3,
            padx=45,
            pady=(15, 0)
        )


        self.accuracy_label = ctk.CTkLabel(
            self.stats_frame,
            text="0%",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        self.accuracy_label.grid(
            row=1,
            column=3,
            padx=45,
            pady=(0, 15)
        )


        # ----------------------------------------------------
        # Word display
        # ----------------------------------------------------

        self.instruction_label = ctk.CTkLabel(
            self.main_frame,
            text="Press START GAME to begin",
            font=ctk.CTkFont(size=15)
        )

        self.instruction_label.pack(
            pady=(10, 5)
        )


        self.word_label = ctk.CTkLabel(
            self.main_frame,
            text="READY?",
            font=ctk.CTkFont(
                size=42,
                weight="bold"
            )
        )

        self.word_label.pack(
            pady=15
        )


        # ----------------------------------------------------
        # Input box
        # ----------------------------------------------------

        self.input_box = ctk.CTkEntry(
            self.main_frame,
            width=500,
            height=55,
            placeholder_text="Type the word here...",
            font=ctk.CTkFont(size=19),
            justify="center"
        )

        self.input_box.pack(
            pady=10
        )

        self.input_box.bind(
            "<Return>",
            self.check_word
        )


        # ----------------------------------------------------
        # Buttons
        # ----------------------------------------------------

        self.button_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        self.button_frame.pack(
            pady=20
        )


        self.start_button = ctk.CTkButton(
            self.button_frame,
            text="▶ START GAME",
            width=180,
            height=45,
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            ),
            command=self.start_game
        )

        self.start_button.pack(
            side="left",
            padx=10
        )


        self.reset_button = ctk.CTkButton(
            self.button_frame,
            text="↻ RESET",
            width=130,
            height=45,
            command=self.reset_game
        )

        self.reset_button.pack(
            side="left",
            padx=10
        )


        # ----------------------------------------------------
        # Bottom information
        # ----------------------------------------------------

        self.best_score_label = ctk.CTkLabel(
            self.main_frame,
            text=f"🏆 Best Score: {self.best_score}",
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            )
        )

        self.best_score_label.pack(
            pady=(5, 5)
        )


        self.status_label = ctk.CTkLabel(
            self.main_frame,
            text="Choose a difficulty and start the game.",
            font=ctk.CTkFont(size=13)
        )

        self.status_label.pack(
            pady=(0, 15)
        )


    # ========================================================
    # CHANGE DIFFICULTY
    # ========================================================

    def change_difficulty(self, selected):

        self.difficulty = selected

        if selected == "Easy":
            self.time_limit = 60
        elif selected == "Medium":
            self.time_limit = 45
        else:
            self.time_limit = 30

        if not self.game_running:

            self.time_left = self.time_limit

            self.time_label.configure(
                text=str(self.time_left)
            )

            self.status_label.configure(
                text=f"{selected} mode selected • "
                     f"{self.time_limit} seconds"
            )


    # ========================================================
    # GET WORD LIST
    # ========================================================

    def get_word_list(self):

        if self.difficulty == "Easy":
            return EASY_WORDS

        elif self.difficulty == "Medium":
            return MEDIUM_WORDS

        return HARD_WORDS


    # ========================================================
    # START GAME
    # ========================================================

    def start_game(self):

        if self.game_running:
            return

        self.game_running = True

        self.correct = 0
        self.wrong = 0
        self.total_words = 0

        self.time_left = self.time_limit

        self.start_time = time.time()

        self.start_button.configure(
            text="GAME RUNNING",
            state="disabled"
        )

        self.difficulty_menu.configure(
            state="disabled"
        )

        self.input_box.configure(
            state="normal"
        )

        self.input_box.delete(
            0,
            "end"
        )

        self.input_box.focus()

        self.status_label.configure(
            text="Type the displayed word and press ENTER."
        )

        self.next_word()

        self.update_stats()

        self.update_timer()


    # ========================================================
    # NEXT WORD
    # ========================================================

    def next_word(self):

        words = self.get_word_list()

        self.current_word = random.choice(words)

        self.word_label.configure(
            text=self.current_word
        )

        self.input_box.delete(
            0,
            "end"
        )

        self.input_box.focus()


    # ========================================================
    # CHECK WORD
    # ========================================================

    def check_word(self, event=None):

        if not self.game_running:
            return

        typed_word = self.input_box.get().strip()

        if not typed_word:
            return

        self.total_words += 1

        if typed_word.lower() == self.current_word.lower():

            self.correct += 1

            self.status_label.configure(
                text="✅ Correct! Keep going!"
            )

        else:

            self.wrong += 1

            self.status_label.configure(
                text=f"❌ Wrong! The word was '{self.current_word}'."
            )

        self.update_stats()

        self.next_word()


    # ========================================================
    # UPDATE TIMER
    # ========================================================

    def update_timer(self):

        if not self.game_running:
            return

        elapsed = time.time() - self.start_time

        self.time_left = max(
            0,
            self.time_limit - int(elapsed)
        )

        self.time_label.configure(
            text=str(self.time_left)
        )

        if self.time_left <= 0:

            self.end_game()

        else:

            self.after(
                250,
                self.update_timer
            )


    # ========================================================
    # UPDATE STATISTICS
    # ========================================================

    def update_stats(self):

        self.correct_label.configure(
            text=str(self.correct)
        )

        self.wrong_label.configure(
            text=str(self.wrong)
        )

        if self.total_words > 0:

            accuracy = (
                self.correct /
                self.total_words
            ) * 100

        else:

            accuracy = 0

        self.accuracy_label.configure(
            text=f"{accuracy:.1f}%"
        )


    # ========================================================
    # CALCULATE SCORE
    # ========================================================

    def calculate_score(self, accuracy):

        score = self.correct * 10

        if accuracy >= 90:

            score += 20

        elif accuracy >= 75:

            score += 10

        return score


    # ========================================================
    # CALCULATE WPM
    # ========================================================

    def calculate_wpm(self):

        if not self.start_time:
            return 0

        elapsed = time.time() - self.start_time

        elapsed_minutes = elapsed / 60

        if elapsed_minutes <= 0:
            return 0

        return self.correct / elapsed_minutes


    # ========================================================
    # END GAME
    # ========================================================

    def end_game(self):

        if not self.game_running:
            return

        self.game_running = False

        self.time_left = 0

        self.time_label.configure(
            text="0"
        )

        self.input_box.configure(
            state="disabled"
        )

        self.start_button.configure(
            text="▶ START GAME",
            state="normal"
        )

        self.difficulty_menu.configure(
            state="normal"
        )

        # ----------------------------------------------------
        # Calculate results
        # ----------------------------------------------------

        if self.total_words > 0:

            accuracy = (
                self.correct /
                self.total_words
            ) * 100

        else:

            accuracy = 0

        wpm = self.calculate_wpm()

        score = self.calculate_score(
            accuracy
        )

        new_best = score > self.best_score

        if new_best:

            self.best_score = score

            self.save_best_score(
                self.best_score
            )

            self.best_score_label.configure(
                text=f"🏆 Best Score: {self.best_score}"
            )

        # ----------------------------------------------------
        # Display result
        # ----------------------------------------------------

        self.word_label.configure(
            text="GAME OVER!"
        )

        if new_best:

            self.status_label.configure(
                text="🎉 NEW BEST SCORE!"
            )

        else:

            self.status_label.configure(
                text="Challenge completed! Try again to improve."
            )

        self.show_results(
            wpm,
            accuracy,
            score,
            new_best
        )


    # ========================================================
    # SHOW RESULTS
    # ========================================================

    def show_results(
        self,
        wpm,
        accuracy,
        score,
        new_best
    ):

        result_window = ctk.CTkToplevel(self)

        result_window.title("🏆 Game Results")

        result_window.geometry(
            "500x500"
        )

        result_window.resizable(
            False,
            False
        )

        result_window.transient(
            self
        )

        result_window.grab_set()


        # ----------------------------------------------------
        # Title
        # ----------------------------------------------------

        title = ctk.CTkLabel(
            result_window,
            text="🏆 GAME RESULTS",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        title.pack(
            pady=(30, 20)
        )


        # ----------------------------------------------------
        # Results
        # ----------------------------------------------------

        results = [
            ("Correct Words", self.correct),
            ("Wrong Words", self.wrong),
            ("Accuracy", f"{accuracy:.1f}%"),
            ("Words Per Minute", f"{wpm:.1f}"),
            ("Score", score)
        ]

        for label, value in results:

            frame = ctk.CTkFrame(
                result_window,
                fg_color="transparent"
            )

            frame.pack(
                fill="x",
                padx=60,
                pady=6
            )

            name_label = ctk.CTkLabel(
                frame,
                text=label,
                font=ctk.CTkFont(
                    size=16
                )
            )

            name_label.pack(
                side="left"
            )

            value_label = ctk.CTkLabel(
                frame,
                text=str(value),
                font=ctk.CTkFont(
                    size=17,
                    weight="bold"
                )
            )

            value_label.pack(
                side="right"
            )


        # ----------------------------------------------------
        # New best message
        # ----------------------------------------------------

        if new_best:

            message = ctk.CTkLabel(
                result_window,
                text="🎉 Congratulations!\nYou achieved a new best score!",
                font=ctk.CTkFont(
                    size=16,
                    weight="bold"
                )
            )

            message.pack(
                pady=20
            )


        # ----------------------------------------------------
        # Close button
        # ----------------------------------------------------

        close_button = ctk.CTkButton(
            result_window,
            text="Continue",
            width=180,
            height=40,
            command=result_window.destroy
        )

        close_button.pack(
            pady=10
        )


    # ========================================================
    # RESET GAME
    # ========================================================

    def reset_game(self):

        self.game_running = False

        self.correct = 0
        self.wrong = 0
        self.total_words = 0

        self.current_word = ""

        self.time_left = self.time_limit

        self.start_time = None

        self.time_label.configure(
            text=str(self.time_limit)
        )

        self.word_label.configure(
            text="READY?"
        )

        self.input_box.configure(
            state="normal"
        )

        self.input_box.delete(
            0,
            "end"
        )

        self.start_button.configure(
            text="▶ START GAME",
            state="normal"
        )

        self.difficulty_menu.configure(
            state="normal"
        )

        self.status_label.configure(
            text="Choose a difficulty and start the game."
        )

        self.update_stats()


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":

    app = TypingChallenge()

    app.mainloop()