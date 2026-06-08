import tkinter as tk
from tkinter import ttk, messagebox


class MultiPageApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Multi-Page Application")
        self.root.geometry("800x600")

        # Store all pages
        self.pages = {}
        self.current_page = None

        # Container for all pages
        self.container = tk.Frame(root)
        self.container.pack(fill="both", expand=True)

        # Create initial pages
        self.create_home_page()
        self.create_settings_page()
        self.create_about_page()
        self.create_profile_page()

        # Show home page first
        self.show_page("home")

    def create_home_page(self):
        """Create the home page with navigation buttons"""
        page = tk.Frame(self.container, bg="#2c3e50")

        # Title
        title = tk.Label(page, text="Home Page", font=("Arial", 32, "bold"),
                         bg="#2c3e50", fg="white")
        title.pack(pady=50)

        # Subtitle
        subtitle = tk.Label(page, text="Welcome to the Multi-Page Application",
                            font=("Arial", 14), bg="#2c3e50", fg="#ecf0f1")
        subtitle.pack(pady=10)

        # Button frame
        btn_frame = tk.Frame(page, bg="#2c3e50")
        btn_frame.pack(pady=50)

        # Navigation buttons
        buttons = [
            ("Settings", "settings", "#3498db"),
            ("Profile", "profile", "#e74c3c"),
            ("About", "about", "#2ecc71")
        ]

        for text, page_name, color in buttons:
            btn = tk.Button(btn_frame, text=text, font=("Arial", 14, "bold"),
                            bg=color, fg="white", width=15, height=2,
                            relief="flat", cursor="hand2",
                            command=lambda p=page_name: self.show_page(p))
            btn.pack(pady=10)

            # Hover effects
            btn.bind("<Enter>", lambda e, b=btn, c=color: b.config(bg=self.lighten_color(c)))
            btn.bind("<Leave>", lambda e, b=btn, c=color: b.config(bg=c))

        self.pages["home"] = page

    def create_settings_page(self):
        """Create the settings page"""
        page = tk.Frame(self.container, bg="#34495e")

        # Title
        title = tk.Label(page, text="Settings", font=("Arial", 28, "bold"),
                         bg="#34495e", fg="white")
        title.pack(pady=30)

        # Settings frame
        settings_frame = tk.Frame(page, bg="#34495e")
        settings_frame.pack(pady=20)

        # Sample settings
        settings = [
            ("Theme:", ["Light", "Dark", "Auto"]),
            ("Language:", ["English", "Spanish", "French"]),
            ("Font Size:", ["Small", "Medium", "Large"])
        ]

        for i, (label_text, options) in enumerate(settings):
            label = tk.Label(settings_frame, text=label_text, font=("Arial", 12),
                             bg="#34495e", fg="white")
            label.grid(row=i, column=0, padx=20, pady=15, sticky="w")

            combo = ttk.Combobox(settings_frame, values=options, state="readonly",
                                 width=20, font=("Arial", 11))
            combo.set(options[0])
            combo.grid(row=i, column=1, padx=20, pady=15)

        # Save button
        save_btn = tk.Button(page, text="Save Settings", font=("Arial", 12, "bold"),
                             bg="#27ae60", fg="white", width=15, height=2,
                             relief="flat", cursor="hand2",
                             command=lambda: messagebox.showinfo("Success", "Settings saved!"))
        save_btn.pack(pady=20)

        # Back button
        self.add_back_button(page, "#34495e")

        self.pages["settings"] = page

    def create_about_page(self):
        """Create the about page"""
        page = tk.Frame(self.container, bg="#16a085")

        # Title
        title = tk.Label(page, text="Studying", font=("Arial", 28, "bold"),
                         bg="#16a085", fg="white")
        title.pack(pady=30)

        # Info frame
        info_frame = tk.Frame(page, bg="#1abc9c", relief="ridge", bd=3)
        info_frame.pack(pady=20, padx=50, fill="both", expand=True)

        # About text
        about_text = """
        This will be where a break down my courses and my progress on each of them. 
        And what I need to do for each of them.
        """

        text_label = tk.Label(info_frame, text=about_text, font=("Arial", 12),
                              bg="#1abc9c", fg="white", justify="left")
        text_label.pack(pady=40, padx=40)

        # Back button
        self.add_back_button(page, "#16a085")

        self.pages["about"] = page

    def create_profile_page(self):
        """Create the profile page"""
        page = tk.Frame(self.container, bg="#c0392b")

        # Title
        title = tk.Label(page, text="User Profile", font=("Arial", 28, "bold"),
                         bg="#c0392b", fg="white")
        title.pack(pady=30)

        # Profile frame
        profile_frame = tk.Frame(page, bg="#e74c3c", relief="groove", bd=3)
        profile_frame.pack(pady=20, padx=100)

        # Profile info
        profile_data = [
            ("Name:", "John Doe"),
            ("Email:", "john.doe@example.com"),
            ("Role:", "Administrator"),
            ("Member Since:", "January 2024")
        ]

        for label_text, value in profile_data:
            row_frame = tk.Frame(profile_frame, bg="#e74c3c")
            row_frame.pack(pady=10, padx=30, fill="x")

            label = tk.Label(row_frame, text=label_text, font=("Arial", 12, "bold"),
                             bg="#e74c3c", fg="white", width=15, anchor="w")
            label.pack(side="left")

            value_label = tk.Label(row_frame, text=value, font=("Arial", 12),
                                   bg="#e74c3c", fg="white", anchor="w")
            value_label.pack(side="left", padx=10)

        # Edit button
        edit_btn = tk.Button(page, text="Edit Profile", font=("Arial", 12, "bold"),
                             bg="#f39c12", fg="white", width=15, height=2,
                             relief="flat", cursor="hand2",
                             command=lambda: messagebox.showinfo("Edit", "Edit profile clicked!"))
        edit_btn.pack(pady=20)

        # Back button
        self.add_back_button(page, "#c0392b")

        self.pages["profile"] = page

    def add_back_button(self, page, bg_color):
        """Add a back to home button"""
        back_btn = tk.Button(page, text="← Back to Home", font=("Arial", 11),
                             bg="#95a5a6", fg="white", width=15,
                             relief="flat", cursor="hand2",
                             command=lambda: self.show_page("home"))
        back_btn.pack(side="bottom", pady=20)

    def show_page(self, page_name):
        """Show the specified page"""
        if self.current_page:
            self.current_page.pack_forget()

        page = self.pages.get(page_name)
        if page:
            page.pack(fill="both", expand=True)
            self.current_page = page

    def lighten_color(self, hex_color):
        """Lighten a hex color for hover effect"""
        # Simple lightening by adding to RGB values
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
        lighter = tuple(min(255, c + 30) for c in rgb)
        return f'#{lighter[0]:02x}{lighter[1]:02x}{lighter[2]:02x}'

    def add_custom_page(self, name, page_frame):
        """Add a custom page to the application"""
        self.pages[name] = page_frame


# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = MultiPageApp(root)
    root.mainloop()