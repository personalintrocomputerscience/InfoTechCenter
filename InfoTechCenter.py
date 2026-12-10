
import tkinter as tk
from tkinter import messagebox
from datetime import datetime


class HomeScreen(tk.Frame):

    def __init__(self, parent, on_back=None):
        super().__init__(parent, bg="#10151D")

        self.parent = parent
        self.on_back = on_back

        self.pack(fill="both", expand=True)

        self.create_header()
        self.create_dashboard()
        self.create_footer()

        self.update_clock()

    # ---------------- HEADER ----------------

    def create_header(self):

        header = tk.Frame(self, bg="#10151D")
        header.pack(fill="x", padx=35, pady=(25, 10))

        title_area = tk.Frame(header, bg="#10151D")
        title_area.pack(side="left")

        tk.Label(
            title_area,
            text="DRIVE OS",
            font=("Arial", 27, "bold"),
            fg="#FFFFFF",
            bg="#10151D"
        ).pack(anchor="w")

        tk.Label(
            title_area,
            text="YOUR DRIVE. YOUR EXPERIENCE.",
            font=("Arial", 9, "bold"),
            fg="#7F91A8",
            bg="#10151D"
        ).pack(anchor="w")

        self.clock_label = tk.Label(
            header,
            text="",
            font=("Arial", 19, "bold"),
            fg="#FFFFFF",
            bg="#10151D",
            justify="right"
        )

        self.clock_label.pack(side="right", anchor="e")

    # ---------------- DASHBOARD ----------------

    def create_dashboard(self):

        content = tk.Frame(self, bg="#10151D")
        content.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=15
        )

        tk.Label(
            content,
            text="HOME DASHBOARD",
            font=("Arial", 17, "bold"),
            fg="#FFFFFF",
            bg="#10151D"
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            content,
            text="Everything you need, all in one place.",
            font=("Arial", 10),
            fg="#8B9AAF",
            bg="#10151D"
        ).pack(anchor="w", pady=(0, 20))

        grid = tk.Frame(content, bg="#10151D")
        grid.pack(fill="both", expand=True)

        for column in range(3):
            grid.grid_columnconfigure(column, weight=1)

        for row in range(2):
            grid.grid_rowconfigure(row, weight=1)

        modules = [
            (
                "RADIO",
                "Music and audio controls",
                self.open_radio
            ),
            (
                "BLUETOOTH",
                "Connected devices",
                self.open_bluetooth
            ),
            (
                "CAR TEMPERATURE",
                "View cabin temperature",
                self.open_temperature
            ),
            (
                "NAVIGATION",
                "Journey and destination tools",
                self.open_navigation
            ),
            (
                "PASSENGERS",
                "Passenger profiles",
                self.open_passengers
            ),
            (
                "SETTINGS",
                "Customize DRIVE OS",
                self.open_settings
            )
        ]

        for index, (name, description, command) in enumerate(modules):

            row = index // 3
            column = index % 3

            card = self.create_card(
                grid,
                name,
                description,
                command
            )

            card.grid(
                row=row,
                column=column,
                sticky="nsew",
                padx=8,
                pady=8
            )

    # ---------------- MODULE CARDS ----------------

    def create_card(self, parent, name, description, command):

        card = tk.Frame(
            parent,
            bg="#1B2635",
            highlightbackground="#34445A",
            highlightthickness=1
        )

        tk.Label(
            card,
            text=name,
            font=("Arial", 14, "bold"),
            fg="#FFFFFF",
            bg="#1B2635",
            wraplength=180
        ).pack(
            anchor="w",
            padx=18,
            pady=(22, 8)
        )

        tk.Label(
            card,
            text=description,
            font=("Arial", 9),
            fg="#AAB8C9",
            bg="#1B2635",
            wraplength=180,
            justify="left"
        ).pack(
            anchor="w",
            padx=18
        )

        tk.Button(
            card,
            text="OPEN MODULE",
            font=("Arial", 9, "bold"),
            fg="#FFFFFF",
            bg="#2878D0",
            activebackground="#3992EF",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            command=command
        ).pack(
            anchor="w",
            padx=18,
            pady=18
        )

        return card

    # ---------------- MODULE ACTIONS ----------------

    def open_radio(self):

        self.show_message(
            "RADIO",
            "Your radio and media module will open here."
        )

    def open_bluetooth(self):

        self.show_message(
            "BLUETOOTH",
            "Your Bluetooth module will open here."
        )

    def open_temperature(self):

        self.show_message(
            "CAR TEMPERATURE",
            "Your car temperature module will open here."
        )

    def open_navigation(self):

        self.show_message(
            "NAVIGATION",
            "Your navigation module will open here."
        )

    def open_passengers(self):

        self.show_message(
            "PASSENGERS",
            "Your passenger profiles will open here."
        )

    def open_settings(self):

        self.show_message(
            "SETTINGS",
            "Your DRIVE OS settings will open here."
        )

    def show_message(self, title, message):

        messagebox.showinfo(title, message, parent=self)

    # ---------------- FOOTER ----------------

    def create_footer(self):

        footer = tk.Frame(
            self,
            bg="#172231"
        )

        footer.pack(
            fill="x",
            side="bottom"
        )

        tk.Label(
            footer,
            text="DRIVE OS  |  SYSTEM READY",
            font=("Arial", 9, "bold"),
            fg="#7F91A8",
            bg="#172231"
        ).pack(
            side="left",
            padx=25,
            pady=13
        )

        tk.Label(
            footer,
            text="Use controls only when safely parked.",
            font=("Arial", 9),
            fg="#7F91A8",
            bg="#172231"
        ).pack(
            side="right",
            padx=25,
            pady=13
        )

    # ---------------- CLOCK ----------------

    def update_clock(self):

        now = datetime.now()

        self.clock_label.config(
            text=now.strftime("%I:%M %p\n%A, %B %d")
        )

        self.after(1000, self.update_clock)


# ==================================================
# RUN HOME SCREEN
# ==================================================

if __name__ == "__main__":

    root = tk.Tk()

    root.title("DRIVE OS - Home")

    root.geometry("1100x700")

    root.minsize(800, 500)

    root.configure(bg="#10151D")

    app = HomeScreen(root)

    root.mainloop()
