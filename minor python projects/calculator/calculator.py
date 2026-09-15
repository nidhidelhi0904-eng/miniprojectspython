import customtkinter as ctk
from tkinter import messagebox
import math
import json
import os


# ============================================================
# PROJECT 10 - SMART SCIENTIFIC CALCULATOR
# ============================================================

HISTORY_FILE = "calculator_history.json"


# ============================================================
# APPEARANCE
# ============================================================

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


# ============================================================
# MAIN APPLICATION
# ============================================================

class SmartCalculator(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("🧮 Smart Scientific Calculator")
        self.geometry("650x820")
        self.minsize(600, 750)

        # Calculator state
        self.memory = 0
        self.last_answer = 0

        self.create_gui()


    # ========================================================
    # CREATE GUI
    # ========================================================

    def create_gui(self):

        # ----------------------------------------------------
        # Main frame
        # ----------------------------------------------------

        self.main_frame = ctk.CTkFrame(
            self,
            corner_radius=20
        )

        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )


        # ----------------------------------------------------
        # Header
        # ----------------------------------------------------

        icon = ctk.CTkLabel(
            self.main_frame,
            text="🧮",
            font=ctk.CTkFont(size=40)
        )

        icon.pack(
            pady=(15, 0)
        )


        title = ctk.CTkLabel(
            self.main_frame,
            text="SMART SCIENTIFIC CALCULATOR",
            font=ctk.CTkFont(
                size=25,
                weight="bold"
            )
        )

        title.pack(
            pady=(2, 2)
        )


        subtitle = ctk.CTkLabel(
            self.main_frame,
            text="Calculate • Explore • Remember",
            font=ctk.CTkFont(size=13)
        )

        subtitle.pack(
            pady=(0, 15)
        )


        # ----------------------------------------------------
        # Display
        # ----------------------------------------------------

        self.display_frame = ctk.CTkFrame(
            self.main_frame,
            corner_radius=15
        )

        self.display_frame.pack(
            fill="x",
            padx=25,
            pady=(0, 12)
        )


        self.expression_label = ctk.CTkLabel(
            self.display_frame,
            text="",
            anchor="e",
            font=ctk.CTkFont(size=17)
        )

        self.expression_label.pack(
            fill="x",
            padx=20,
            pady=(12, 0)
        )


        self.display = ctk.CTkEntry(
            self.display_frame,
            height=60,
            justify="right",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        self.display.pack(
            fill="x",
            padx=15,
            pady=(5, 15)
        )

        self.display.insert(0, "")


        # ----------------------------------------------------
        # Memory indicator
        # ----------------------------------------------------

        self.memory_label = ctk.CTkLabel(
            self.main_frame,
            text="Memory: 0",
            font=ctk.CTkFont(size=13)
        )

        self.memory_label.pack(
            pady=(0, 8)
        )


        # ----------------------------------------------------
        # Scientific buttons
        # ----------------------------------------------------

        scientific_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        scientific_frame.pack(
            fill="x",
            padx=25,
            pady=3
        )


        scientific_buttons = [
            ("sin", self.sin),
            ("cos", self.cos),
            ("tan", self.tan),
            ("√", self.square_root),
            ("x²", self.square),
            ("xʸ", self.power),
            ("log", self.log),
            ("ln", self.ln),
            ("π", self.pi),
            ("e", self.e_constant),
        ]


        for column in range(5):

            scientific_frame.grid_columnconfigure(
                column,
                weight=1
            )


        for index, (text, command) in enumerate(
            scientific_buttons
        ):

            row = index // 5
            column = index % 5

            button = ctk.CTkButton(
                scientific_frame,
                text=text,
                height=40,
                font=ctk.CTkFont(
                    size=14,
                    weight="bold"
                ),
                command=command
            )

            button.grid(
                row=row,
                column=column,
                padx=3,
                pady=3,
                sticky="ew"
            )


        # ----------------------------------------------------
        # Memory buttons
        # ----------------------------------------------------

        memory_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        memory_frame.pack(
            fill="x",
            padx=25,
            pady=5
        )


        memory_buttons = [
            ("M+", self.memory_add),
            ("M-", self.memory_subtract),
            ("MR", self.memory_recall),
            ("MC", self.memory_clear),
            ("ANS", self.use_answer)
        ]


        for column in range(5):

            memory_frame.grid_columnconfigure(
                column,
                weight=1
            )


        for column, (text, command) in enumerate(
            memory_buttons
        ):

            button = ctk.CTkButton(
                memory_frame,
                text=text,
                height=38,
                font=ctk.CTkFont(size=13),
                command=command
            )

            button.grid(
                row=0,
                column=column,
                padx=3,
                pady=3,
                sticky="ew"
            )


        # ----------------------------------------------------
        # Calculator buttons
        # ----------------------------------------------------

        buttons_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        buttons_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=5
        )


        for row in range(5):

            buttons_frame.grid_rowconfigure(
                row,
                weight=1
            )


        for column in range(4):

            buttons_frame.grid_columnconfigure(
                column,
                weight=1
            )


        calculator_buttons = [

            ("C", self.clear),
            ("⌫", self.backspace),
            ("(", lambda: self.add_text("(")),
            (")", lambda: self.add_text(")")),

            ("7", lambda: self.add_text("7")),
            ("8", lambda: self.add_text("8")),
            ("9", lambda: self.add_text("9")),
            ("÷", lambda: self.add_text("/")),

            ("4", lambda: self.add_text("4")),
            ("5", lambda: self.add_text("5")),
            ("6", lambda: self.add_text("6")),
            ("×", lambda: self.add_text("*")),

            ("1", lambda: self.add_text("1")),
            ("2", lambda: self.add_text("2")),
            ("3", lambda: self.add_text("3")),
            ("−", lambda: self.add_text("-")),

            ("0", lambda: self.add_text("0")),
            (".", lambda: self.add_text(".")),
            ("%", self.percentage),
            ("+", lambda: self.add_text("+"))
        ]


        for index, (text, command) in enumerate(
            calculator_buttons
        ):

            row = index // 4
            column = index % 4


            button = ctk.CTkButton(
                buttons_frame,
                text=text,
                height=50,
                font=ctk.CTkFont(
                    size=18,
                    weight="bold"
                ),
                command=command
            )


            button.grid(
                row=row,
                column=column,
                padx=4,
                pady=4,
                sticky="nsew"
            )


        # ----------------------------------------------------
        # Equals button
        # ----------------------------------------------------

        equals_button = ctk.CTkButton(
            buttons_frame,
            text="=",
            height=55,
            font=ctk.CTkFont(
                size=22,
                weight="bold"
            ),
            command=self.calculate
        )

        equals_button.grid(
            row=5,
            column=0,
            columnspan=4,
            padx=4,
            pady=5,
            sticky="nsew"
        )


        # ----------------------------------------------------
        # Bottom controls
        # ----------------------------------------------------

        bottom_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        bottom_frame.pack(
            pady=(5, 15)
        )


        history_button = ctk.CTkButton(
            bottom_frame,
            text="📜 Calculation History",
            width=180,
            command=self.show_history
        )

        history_button.pack(
            side="left",
            padx=5
        )


        clear_history_button = ctk.CTkButton(
            bottom_frame,
            text="🗑️ Clear History",
            width=150,
            command=self.clear_history
        )

        clear_history_button.pack(
            side="left",
            padx=5
        )


        # ----------------------------------------------------
        # Keyboard support
        # ----------------------------------------------------

        self.bind(
            "<Return>",
            lambda event: self.calculate()
        )

        self.bind(
            "<Escape>",
            lambda event: self.clear()
        )


    # ========================================================
    # DISPLAY FUNCTIONS
    # ========================================================

    def add_text(self, text):

        self.display.insert(
            "end",
            text
        )


    def clear(self):

        self.display.delete(
            0,
            "end"
        )

        self.expression_label.configure(
            text=""
        )


    def backspace(self):

        current = self.display.get()

        if current:

            self.display.delete(
                len(current) - 1,
                "end"
            )


    # ========================================================
    # SAFE CALCULATION
    # ========================================================

    def evaluate_expression(self):

        expression = self.display.get().strip()

        if not expression:
            raise ValueError("Please enter a calculation.")

        allowed_names = {
            "pi": math.pi,
            "e": math.e
        }

        result = eval(
            expression,
            {
                "__builtins__": {}
            },
            allowed_names
        )

        if not isinstance(
            result,
            (int, float)
        ):

            raise ValueError(
                "Invalid calculation."
            )

        if not math.isfinite(result):

            raise ValueError(
                "Result is not a finite number."
            )

        return result


    # ========================================================
    # CALCULATE
    # ========================================================

    def calculate(self):

        expression = self.display.get().strip()

        if not expression:
            return

        try:

            result = self.evaluate_expression()

            self.expression_label.configure(
                text=f"{expression} ="
            )

            self.display.delete(
                0,
                "end"
            )

            self.display.insert(
                0,
                self.format_result(result)
            )

            self.last_answer = result

            self.save_calculation(
                expression,
                result
            )


        except ZeroDivisionError:

            messagebox.showerror(
                "Calculation Error",
                "Cannot divide by zero."
            )


        except (
            ValueError,
            SyntaxError,
            TypeError,
            NameError
        ) as error:

            messagebox.showerror(
                "Calculation Error",
                f"Invalid calculation.\n\n{error}"
            )


    # ========================================================
    # FORMAT RESULT
    # ========================================================

    def format_result(self, result):

        if isinstance(
            result,
            float
        ):

            if result.is_integer():

                return str(int(result))

            return f"{result:.12g}"

        return str(result)


    # ========================================================
    # SCIENTIFIC FUNCTIONS
    # ========================================================

    def get_number(self):

        value = self.display.get().strip()

        if not value:

            raise ValueError(
                "Enter a number first."
            )

        try:

            return float(value)

        except ValueError:

            raise ValueError(
                "Please enter a valid number."
            )


    def replace_with_result(
        self,
        result,
        operation
    ):

        self.expression_label.configure(
            text=operation
        )

        self.display.delete(
            0,
            "end"
        )

        self.display.insert(
            0,
            self.format_result(result)
        )

        self.last_answer = result

        self.save_calculation(
            operation,
            result
        )


    def sin(self):

        try:

            value = self.get_number()

            result = math.sin(
                math.radians(value)
            )

            self.replace_with_result(
                result,
                f"sin({value}°)"
            )

        except ValueError as error:

            messagebox.showerror(
                "Error",
                str(error)
            )


    def cos(self):

        try:

            value = self.get_number()

            result = math.cos(
                math.radians(value)
            )

            self.replace_with_result(
                result,
                f"cos({value}°)"
            )

        except ValueError as error:

            messagebox.showerror(
                "Error",
                str(error)
            )


    def tan(self):

        try:

            value = self.get_number()

            result = math.tan(
                math.radians(value)
            )

            self.replace_with_result(
                result,
                f"tan({value}°)"
            )

        except ValueError as error:

            messagebox.showerror(
                "Error",
                str(error)
            )


    def square_root(self):

        try:

            value = self.get_number()

            if value < 0:

                raise ValueError(
                    "Square root of a negative number "
                    "is not supported."
                )

            result = math.sqrt(value)

            self.replace_with_result(
                result,
                f"√({value})"
            )

        except ValueError as error:

            messagebox.showerror(
                "Error",
                str(error)
            )


    def square(self):

        try:

            value = self.get_number()

            result = value ** 2

            self.replace_with_result(
                result,
                f"{value}²"
            )

        except ValueError as error:

            messagebox.showerror(
                "Error",
                str(error)
            )


    def power(self):

        try:

            value = self.get_number()

            self.display.delete(
                0,
                "end"
            )

            self.display.insert(
                0,
                f"{value}**"
            )

            self.status_message(
                "Enter the exponent and press ="
            )

        except ValueError as error:

            messagebox.showerror(
                "Error",
                str(error)
            )


    def percentage(self):

        try:

            value = self.get_number()

            result = value / 100

            self.replace_with_result(
                result,
                f"{value}%"
            )

        except ValueError as error:

            messagebox.showerror(
                "Error",
                str(error)
            )


    def log(self):

        try:

            value = self.get_number()

            if value <= 0:

                raise ValueError(
                    "Logarithm is defined only for "
                    "positive numbers."
                )

            result = math.log10(value)

            self.replace_with_result(
                result,
                f"log({value})"
            )

        except ValueError as error:

            messagebox.showerror(
                "Error",
                str(error)
            )


    def ln(self):

        try:

            value = self.get_number()

            if value <= 0:

                raise ValueError(
                    "Natural logarithm requires "
                    "a positive number."
                )

            result = math.log(value)

            self.replace_with_result(
                result,
                f"ln({value})"
            )

        except ValueError as error:

            messagebox.showerror(
                "Error",
                str(error)
            )


    def pi(self):

        self.add_text(
            str(math.pi)
        )


    def e_constant(self):

        self.add_text(
            str(math.e)
        )


    # ========================================================
    # MEMORY FUNCTIONS
    # ========================================================

    def get_current_value(self):

        try:

            return self.get_number()

        except ValueError as error:

            messagebox.showerror(
                "Memory Error",
                str(error)
            )

            return None


    def memory_add(self):

        value = self.get_current_value()

        if value is not None:

            self.memory += value

            self.update_memory_label()


    def memory_subtract(self):

        value = self.get_current_value()

        if value is not None:

            self.memory -= value

            self.update_memory_label()


    def memory_recall(self):

        self.display.delete(
            0,
            "end"
        )

        self.display.insert(
            0,
            self.format_result(
                self.memory
            )
        )


    def memory_clear(self):

        self.memory = 0

        self.update_memory_label()


    def update_memory_label(self):

        self.memory_label.configure(
            text=f"Memory: {self.format_result(self.memory)}"
        )


    # ========================================================
    # ANSWER MEMORY
    # ========================================================

    def use_answer(self):

        self.display.delete(
            0,
            "end"
        )

        self.display.insert(
            0,
            self.format_result(
                self.last_answer
            )
        )


    # ========================================================
    # STATUS
    # ========================================================

    def status_message(self, message):

        self.expression_label.configure(
            text=message
        )


    # ========================================================
    # HISTORY - LOAD
    # ========================================================

    def load_history(self):

        if not os.path.exists(
            HISTORY_FILE
        ):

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

        except (
            json.JSONDecodeError,
            OSError
        ):

            pass

        return []


    # ========================================================
    # HISTORY - SAVE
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
                "History Error",
                f"Could not save history:\n{error}"
            )


    # ========================================================
    # SAVE CALCULATION
    # ========================================================

    def save_calculation(
        self,
        expression,
        result
    ):

        history = self.load_history()

        history.append({
            "expression": expression,
            "result": self.format_result(result)
        })

        self.save_history(history)


    # ========================================================
    # SHOW HISTORY
    # ========================================================

    def show_history(self):

        history = self.load_history()

        history_window = ctk.CTkToplevel(
            self
        )

        history_window.title(
            "📜 Calculation History"
        )

        history_window.geometry(
            "550x650"
        )

        history_window.transient(
            self
        )


        title = ctk.CTkLabel(
            history_window,
            text="📜 CALCULATION HISTORY",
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
            width=470,
            height=480
        )

        scroll_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )


        if not history:

            empty_label = ctk.CTkLabel(
                scroll_frame,
                text="No calculations found.",
                font=ctk.CTkFont(size=16)
            )

            empty_label.pack(
                pady=150
            )

        else:

            for number, item in enumerate(
                reversed(history),
                start=1
            ):

                expression = item.get(
                    "expression",
                    "Unknown"
                )

                result = item.get(
                    "result",
                    "Unknown"
                )


                card = ctk.CTkFrame(
                    scroll_frame,
                    corner_radius=10
                )

                card.pack(
                    fill="x",
                    pady=5
                )


                expression_label = ctk.CTkLabel(
                    card,
                    text=f"{number}. {expression}",
                    font=ctk.CTkFont(
                        size=14,
                        weight="bold"
                    ),
                    wraplength=420,
                    justify="left"
                )

                expression_label.pack(
                    anchor="w",
                    padx=15,
                    pady=(10, 3)
                )


                result_label = ctk.CTkLabel(
                    card,
                    text=f"= {result}",
                    font=ctk.CTkFont(
                        size=15
                    )
                )

                result_label.pack(
                    anchor="w",
                    padx=15,
                    pady=(0, 10)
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
                "Calculation history is already empty."
            )

            return


        confirm = messagebox.askyesno(
            "Clear History",
            f"There are {len(history)} saved calculation(s).\n\n"
            "Are you sure you want to clear the history?"
        )


        if confirm:

            self.save_history([])

            messagebox.showinfo(
                "History",
                "✅ Calculation history cleared."
            )


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    app = SmartCalculator()

    app.mainloop()