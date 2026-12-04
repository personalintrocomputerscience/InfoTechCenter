
import tkinter as tk
from datetime import datetime

# ==========================================
# DRIVE OS - WELCOME V2
# Independent Welcome Module
# ==========================================

BG = "#090D14"
PANEL = "#111A27"
PANEL2 = "#19283A"
BLUE = "#36A9FF"
WHITE = "#F2F5FA"
GRAY = "#8492A6"
GREEN = "#42DCA0"

class WelcomeModule(tk.Frame):

    def __init__(self, parent, on_continue=None):
        super().__init__(parent, bg=BG)

        self.on_continue = on_continue
        self.riders = []
        self.driver = ""
        self.vehicle_name = "DRIVE OS"

        self.pack(fill="both", expand=True)

        self.build_interface()

    # ======================================
    # MAIN INTERFACE
    # ======================================

    def build_interface(self):

        # Header
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=30, pady=20)

        self.make_label(
            header, "DRIVE OS", 15, BLUE, True
        ).pack(side="left")

        self.connection = self.make_label(
            header, "● OFFLINE", 10, GRAY
        )
        self.connection.pack(side="right")

        # Clock
        self.clock = self.make_label(
            self, "--:--", 44, WHITE, True
        )
        self.clock.pack(anchor="w", padx=40, pady=(35, 0))

        self.date = self.make_label(
            self, "", 12, GRAY
        )
        self.date.pack(anchor="w", padx=40)

        # Greeting
        self.greeting = self.make_label(
            self, "WELCOME ABOARD", 28, WHITE, True
        )
        self.greeting.pack(anchor="w", padx=40, pady=(35, 5))

        self.message = self.make_label(
            self, "Welcome aboard. Enjoy the journey.",
            12, GRAY
        )
        self.message.pack(anchor="w", padx=40)

        # Riders
        self.build_riders()

        # Information cards
        self.build_status_cards()

        # Footer
        self.build_footer()

        # Clock update
        self.update_clock()

    # ======================================
    # LABEL HELPER
    # ======================================

    def make_label(self, parent, text, size=12,
                   color=WHITE, bold=False):

        return tk.Label(
            parent,
            text=text,
            font=(
                "Arial", size,
                "bold" if bold else "normal"
            ),
            fg=color,
            bg=parent["bg"]
        )

    # ======================================
    # PASSENGERS
    # ======================================

    def build_riders(self):

        self.rider_panel = tk.Frame(
            self, bg=PANEL, padx=20, pady=18
        )

        self.rider_panel.pack(
            fill="x", padx=35, pady=25
        )

        self.make_label(
            self.rider_panel,
            "PASSENGER PROFILES",
            10, BLUE, True
        ).pack(anchor="w")

        self.make_label(
            self.rider_panel,
            "Who's riding today?",
            22, WHITE, True
        ).pack(anchor="w", pady=(10, 15))

        self.rider_entry = tk.Entry(
            self.rider_panel,
            font=("Arial", 13),
            bg=PANEL2,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat"
        )

        self.rider_entry.pack(
            fill="x", ipady=10, pady=5
        )

        self.rider_entry.bind(
            "<Return>",
            lambda event: self.add_rider()
        )

        controls = tk.Frame(
            self.rider_panel, bg=PANEL
        )
        controls.pack(fill="x", pady=10)

        self.rider_display = self.make_label(
            controls,
            "No passengers selected",
            10, GRAY
        )
        self.rider_display.pack(side="left")

        self.make_button(
            controls, "+ ADD RIDER",
            self.add_rider
        ).pack(side="right")

        self.rider_list = tk.Frame(
            self.rider_panel, bg=PANEL
        )
        self.rider_list.pack(fill="x")

    def add_rider(self):

        name = self.rider_entry.get().strip()

        if not name:
            return

        if name in self.riders:
            self.notify("Rider already added")
            return

        self.riders.append(name)

        self.rider_entry.delete(0, "end")

        self.refresh_riders()
        self.notify(name + " added")

    def remove_rider(self, name):

        if name in self.riders:
            self.riders.remove(name)

        self.refresh_riders()

    def refresh_riders(self):

        for widget in self.rider_list.winfo_children():
            widget.destroy()

        if not self.riders:
            self.rider_display.config(
                text="No passengers selected",
                fg=GRAY
            )
            return

        self.rider_display.config(
            text=f"{len(self.riders)} RIDER(S) SELECTED",
            fg=GREEN
        )

        for name in self.riders:

            row = tk.Frame(
                self.rider_list, bg=PANEL
            )
            row.pack(fill="x", pady=3)

            self.make_label(
                row, "● " + name, 11, WHITE
            ).pack(side="left")

            self.make_button(
                row, "REMOVE",
                lambda n=name: self.remove_rider(n)
            ).pack(side="right")

    # ======================================
    # STATUS CARDS
    # ======================================

    def build_status_cards(self):

        container = tk.Frame(self, bg=BG)
        container.pack(
            fill="x", padx=35, pady=(0, 20)
        )

        self.weather = self.create_card(
            container,
            "WEATHER",
            "Unavailable",
            "Connection required"
        )

        self.media = self.create_card(
            container,
            "MEDIA",
            "Ready",
            "No device connected"
        )

        self.bluetooth = self.create_card(
            container,
            "BLUETOOTH",
            "Offline",
            "No connection"
        )

    def create_card(self, parent, title, value, detail):

        card = tk.Frame(
            parent,
            bg=PANEL,
            padx=18,
            pady=18
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=4
        )

        self.make_label(
            card, title, 10, GRAY, True
        ).pack(anchor="w")

        value_label = self.make_label(
            card, value, 17, WHITE, True
        )
        value_label.pack(anchor="w", pady=(12, 4))

        detail_label = self.make_label(
            card, detail, 9, GRAY
        )
        detail_label.pack(anchor="w")

        return value_label, detail_label

    # ======================================
    # CONNECTION STATUS
    # ======================================

    def set_status(self, service, connected):

        cards = {
            "weather": self.weather,
            "media": self.media,
            "bluetooth": self.bluetooth
        }

        if service not in cards:
            return

        value, detail = cards[service]

        if connected:
            value.config(
                text="Connected", fg=GREEN
            )
            detail.config(text="Device available")
        else:
            value.config(
                text="Offline", fg=WHITE
            )
            detail.config(text="Not connected")

    # ======================================
    # CLOCK AND GREETING
    # ======================================

    def update_clock(self):

        now = datetime.now()

        self.clock.config(
            text=now.strftime("%I:%M %p")
        )

        self.date.config(
            text=now.strftime("%A, %B %d, %Y")
        )

        hour = now.hour

        if hour < 12:
            greeting = "GOOD MORNING"
        elif hour < 18:
            greeting = "GOOD AFTERNOON"
        else:
            greeting = "GOOD EVENING"

        self.greeting.config(text=greeting)

        self.after(1000, self.update_clock)

    # ======================================
    # FOOTER
    # ======================================

    def build_footer(self):

        footer = tk.Frame(self, bg=BG)
        footer.pack(
            side="bottom",
            fill="x",
            padx=35,
            pady=20
        )

        self.notification = self.make_label(
            footer, "", 10, BLUE
        )
        self.notification.pack(side="left")

        self.make_button(
            footer,
            "AMBIENT MODE",
            self.ambient_mode
        ).pack(side="left", padx=10)

        self.make_button(
            footer,
            "START JOURNEY",
            self.start_journey,
            accent=True
        ).pack(side="right")

    # ======================================
    # BUTTON HELPER
    # ======================================

    def make_button(self, parent, text,
                    command, accent=False):

        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 10, "bold"),
            fg=BG if accent else WHITE,
            bg=BLUE if accent else PANEL2,
            activebackground=BLUE,
            activeforeground=BG,
            relief="flat",
            bd=0,
            padx=16,
            pady=11,
            cursor="hand2"
        )

    # ======================================
    # NOTIFICATIONS
    # ======================================

    def notify(self, message):

        self.notification.config(text=message)

        self.after(
            2500,
            lambda: self.notification.config(text="")
        )

    # ======================================
    # AMBIENT MODE
    # ======================================

    def ambient_mode(self):

        window = tk.Toplevel(self)
        window.configure(bg=BG)
        window.attributes("-fullscreen", True)

        clock = tk.Label(
            window,
            text="",
            font=("Arial", 75, "bold"),
            fg=BLUE,
            bg=BG
        )
        clock.pack(expand=True)

        date = tk.Label(
            window,
            text="",
            font=("Arial", 13),
            fg=GRAY,
            bg=BG
        )
        date.pack(pady=25)

        def refresh():

            if not window.winfo_exists():
                return

            now = datetime.now()

            clock.config(
                text=now.strftime("%I:%M")
            )

            date.config(
                text=now.strftime("%A, %B %d")
            )

            window.after(1000, refresh)

        window.bind("<Escape>", lambda e: window.destroy())

        refresh()

    # ======================================
    # START JOURNEY
    # ======================================

    def start_journey(self):

        if self.on_continue:
            self.on_continue(self.riders.copy())
        else:
            self.notify("Welcome! Drive safely.")


# ==========================================
# STANDALONE TEST
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()

    root.title("DRIVE OS - WELCOME")
    root.geometry("1100x750")
    root.configure(bg=BG)

    def journey_started(riders):
        print("Journey started")
        print("Riders:", riders)

    welcome = WelcomeModule(
        root,
        on_continue=journey_started
    )

    root.bind(
        "<Escape>",
        lambda event: root.destroy()
    )

    root.mainloop()
