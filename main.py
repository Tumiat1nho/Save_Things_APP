import customtkinter as ctk
import json

class ThingsToSave:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Things to save")
        self.root.geometry("800x600")
    
        # Initialize with dark theme
        self.current_theme = "dark"
        ctk.set_appearance_mode(self.current_theme)
        ctk.set_default_color_theme("blue")

        self.create_widgets()

    def create_widgets(self):
        title = ctk.CTkLabel(self.root, text=("Things to save"), font = ctk.CTkFont(size = 24, weight = "bold"))
        title.pack(pady = 20)

        # Theme toggle button
        self.theme_button = ctk.CTkButton(
            self.root, 
            text="Switch to Light Theme", 
            command=self.toggle_theme,
            fg_color="gray70",
            text_color="black"
        )
        self.theme_button.pack(pady=10)

        self.entry = ctk.CTkEntry(self.root, placeholder_text="Nome")
        self.entry.pack(pady=10, padx=100, fill="x")

        self.entry = ctk.CTkEntry(self.root, placeholder_text="Tipo")
        self.entry.pack(pady=10, padx=100, fill="x")

        self.entry = ctk.CTkEntry(self.root, placeholder_text="Descrição")
        self.entry.pack(pady=10, padx=100, fill="x")
    
    def toggle_theme(self):
        """Toggle between dark and light themes"""
        if self.current_theme == "dark":
            self.current_theme = "light"
            ctk.set_appearance_mode("light")
            self.theme_button.configure(text="Switch to Dark Theme")
        else:
            self.current_theme = "dark"
            ctk.set_appearance_mode("dark")
            self.theme_button.configure(text="Switch to Light Theme")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = ThingsToSave()
    app.run()