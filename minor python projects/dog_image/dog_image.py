import tkinter as tk
from tkinter import ttk, messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO


# ============================================================
# API URLS
# ============================================================

BREED_API_URL = "https://dog.ceo/api/breeds/list/all"

BREED_IMAGE_API_URL = "https://dog.ceo/api/breed/{}/images/random"

RANDOM_IMAGE_API_URL = "https://dog.ceo/api/breeds/image/random"


# ============================================================
# MAIN APPLICATION
# ============================================================

class DogImageExplorer:

    def __init__(self, root):

        self.root = root

        self.root.title("Dog Image Explorer")

        # Larger window
        self.root.geometry("900x850")

        self.root.resizable(False, False)

        # Important:
        # Keep a reference to the image
        self.current_image = None

        self.create_gui()

        self.load_breeds()


    # ========================================================
    # GUI
    # ========================================================

    def create_gui(self):

        # ---------------- TITLE ----------------

        title = tk.Label(
            self.root,
            text="DOG IMAGE EXPLORER",
            font=("Arial", 26, "bold")
        )

        title.pack(pady=(20, 5))


        subtitle = tk.Label(
            self.root,
            text="Explore different dog breeds using the Dog API",
            font=("Arial", 12)
        )

        subtitle.pack(pady=(0, 20))


        # ---------------- BREED ----------------

        breed_label = tk.Label(
            self.root,
            text="Select Dog Breed:",
            font=("Arial", 14, "bold")
        )

        breed_label.pack()


        self.breed_box = ttk.Combobox(
            self.root,
            state="readonly",
            width=35,
            font=("Arial", 13)
        )

        self.breed_box.pack(pady=10)


        # ---------------- BUTTONS ----------------

        button_frame = tk.Frame(self.root)

        button_frame.pack(pady=10)


        get_button = tk.Button(
            button_frame,
            text="GET DOG",
            font=("Arial", 12, "bold"),
            padx=25,
            pady=10,
            command=self.get_dog
        )

        get_button.pack(
            side="left",
            padx=5
        )


        random_button = tk.Button(
            button_frame,
            text="RANDOM DOG",
            font=("Arial", 12),
            padx=25,
            pady=10,
            command=self.get_random_dog
        )

        random_button.pack(
            side="left",
            padx=5
        )


        clear_button = tk.Button(
            button_frame,
            text="CLEAR",
            font=("Arial", 12),
            padx=25,
            pady=10,
            command=self.clear_image
        )

        clear_button.pack(
            side="left",
            padx=5
        )


        # ---------------- BREED NAME ----------------

        self.breed_info = tk.Label(
            self.root,
            text="Select a breed to begin",
            font=("Arial", 16, "bold")
        )

        self.breed_info.pack(pady=15)


        # ====================================================
        # LARGE IMAGE AREA
        # ====================================================

        self.image_frame = tk.Frame(
            self.root,
            width=650,
            height=500,
            bg="white",
            relief="solid",
            borderwidth=2
        )

        self.image_frame.pack(
            padx=20,
            pady=10
        )

        # VERY IMPORTANT
        # Prevent the frame from shrinking
        self.image_frame.pack_propagate(False)


        self.image_label = tk.Label(
            self.image_frame,
            text="DOG IMAGE WILL APPEAR HERE",
            font=("Arial", 14),
            bg="white"
        )

        self.image_label.pack(
            fill="both",
            expand=True
        )


        # ---------------- STATUS ----------------

        self.status_label = tk.Label(
            self.root,
            text="Status: Connecting to API...",
            font=("Arial", 11)
        )

        self.status_label.pack(
            pady=10
        )


    # ========================================================
    # LOAD BREEDS
    # ========================================================

    def load_breeds(self):

        try:

            response = requests.get(
                BREED_API_URL,
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            breeds = list(
                data["message"].keys()
            )

            breeds.sort()

            self.breed_box["values"] = breeds

            if breeds:

                self.breed_box.current(0)

                self.status_label.config(
                    text=(
                        f"Status: {len(breeds)} breeds loaded"
                    )
                )


        except Exception as error:

            self.status_label.config(
                text="Status: API connection failed"
            )

            messagebox.showerror(
                "Error",
                f"Could not load dog breeds.\n\n{error}"
            )


    # ========================================================
    # DOWNLOAD IMAGE
    # ========================================================

    def download_image(self, image_url):

        response = requests.get(
            image_url,
            timeout=15
        )

        response.raise_for_status()

        image_data = BytesIO(
            response.content
        )

        return Image.open(
            image_data
        )


    # ========================================================
    # RESIZE IMAGE
    # ========================================================

    def resize_image(self, image):

        # Large display area
        box_width = 620
        box_height = 470


        # Convert to RGB
        if image.mode not in ("RGB", "RGBA"):

            image = image.convert("RGB")


        # Get original dimensions
        width, height = image.size


        # Calculate scale
        scale_x = box_width / width
        scale_y = box_height / height


        # Use the LARGER scale so the image
        # fills the display area more
        scale = max(
            scale_x,
            scale_y
        )


        new_width = int(
            width * scale
        )

        new_height = int(
            height * scale
        )


        # Resize image
        image = image.resize(
            (new_width, new_height),
            Image.Resampling.LANCZOS
        )


        # Crop the image to the display area
        left = (
            new_width - box_width
        ) // 2

        top = (
            new_height - box_height
        ) // 2

        right = (
            left + box_width
        )

        bottom = (
            top + box_height
        )


        image = image.crop(
            (
                left,
                top,
                right,
                bottom
            )
        )


        return image


    # ========================================================
    # DISPLAY IMAGE
    # ========================================================

    def display_image(
        self,
        image_url,
        breed_name
    ):

        try:

            self.status_label.config(
                text="Status: Downloading image..."
            )

            self.root.update()


            # Download
            image = self.download_image(
                image_url
            )


            # Resize and crop
            image = self.resize_image(
                image
            )


            # Convert for Tkinter
            self.current_image = ImageTk.PhotoImage(
                image
            )


            # Display
            self.image_label.config(
                image=self.current_image,
                text=""
            )


            # Breed information
            self.breed_info.config(
                text=f"Breed: {breed_name.title()}"
            )


            self.status_label.config(
                text="Status: Image loaded successfully"
            )


        except Exception as error:

            self.status_label.config(
                text="Status: Image loading failed"
            )

            messagebox.showerror(
                "Image Error",
                f"Could not display image.\n\n{error}"
            )


    # ========================================================
    # GET SELECTED BREED
    # ========================================================

    def get_dog(self):

        breed = self.breed_box.get()


        if not breed:

            messagebox.showwarning(
                "Select Breed",
                "Please select a breed first."
            )

            return


        try:

            self.status_label.config(
                text="Status: Searching for dog..."
            )

            self.root.update()


            api_url = BREED_IMAGE_API_URL.format(
                breed
            )


            response = requests.get(
                api_url,
                timeout=10
            )

            response.raise_for_status()


            data = response.json()


            image_url = data["message"]


            self.display_image(
                image_url,
                breed
            )


        except Exception as error:

            messagebox.showerror(
                "API Error",
                f"Could not get dog image.\n\n{error}"
            )


    # ========================================================
    # RANDOM DOG
    # ========================================================

    def get_random_dog(self):

        try:

            self.status_label.config(
                text="Status: Finding random dog..."
            )

            self.root.update()


            response = requests.get(
                RANDOM_IMAGE_API_URL,
                timeout=10
            )

            response.raise_for_status()


            data = response.json()


            image_url = data["message"]


            self.display_image(
                image_url,
                "Random Dog"
            )


        except Exception as error:

            messagebox.showerror(
                "API Error",
                f"Could not get random dog.\n\n{error}"
            )


    # ========================================================
    # CLEAR
    # ========================================================

    def clear_image(self):

        self.image_label.config(
            image="",
            text="DOG IMAGE WILL APPEAR HERE"
        )

        self.breed_info.config(
            text="Select a breed to begin"
        )

        self.status_label.config(
            text="Status: Ready"
        )

        self.current_image = None


# ============================================================
# START PROGRAM
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = DogImageExplorer(
        root
    )

    root.mainloop()