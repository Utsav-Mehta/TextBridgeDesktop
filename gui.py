import customtkinter as ctk
from PIL import Image
import threading
import capture
import audio
import gemini_client
import os
import tts

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Screen Share QA with Gemini")
        self.geometry("900x700")

        # Grid configuration
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=0) # Header/Settings
        self.grid_rowconfigure(1, weight=1) # Content

        # --- Header / Settings ---
        self.header_frame = ctk.CTkFrame(self)
        self.header_frame.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
        
        self.header_label = ctk.CTkLabel(self.header_frame, text="TextBridge", font=("Arial", 20, "bold"))
        self.header_label.pack(pady=10)

        # --- Left Column: Capture ---
        self.left_frame = ctk.CTkFrame(self)
        self.left_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
        self.left_frame.grid_columnconfigure(0, weight=1)
        self.left_frame.grid_rowconfigure(2, weight=1) # Image area

        self.window_label = ctk.CTkLabel(self.left_frame, text="Select Window to Share:", font=("Arial", 16, "bold"))
        self.window_label.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="w")

        self.window_option_menu = ctk.CTkOptionMenu(self.left_frame, values=["Refresh to list windows..."])
        self.window_option_menu.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
        self.window_option_menu.set("Select a window")

        self.refresh_btn = ctk.CTkButton(self.left_frame, text="Refresh Windows", command=self.refresh_windows)
        self.refresh_btn.grid(row=1, column=1, padx=5, pady=10)

        self.capture_btn = ctk.CTkButton(self.left_frame, text="Share Window (Capture)", command=self.capture_action)
        self.capture_btn.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

        self.image_label = ctk.CTkLabel(self.left_frame, text="[No Image Captured]", fg_color="gray20", corner_radius=10)
        self.image_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")
        
        self.current_image = None

        # --- Right Column: QA ---
        self.right_frame = ctk.CTkFrame(self)
        self.right_frame.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")
        self.right_frame.grid_columnconfigure(0, weight=1)
        self.right_frame.grid_rowconfigure(3, weight=1) # Response area

        self.qa_label = ctk.CTkLabel(self.right_frame, text="Ask a Question:", font=("Arial", 16, "bold"))
        self.qa_label.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="w")

        self.record_btn = ctk.CTkButton(self.right_frame, text="Record Question (Mic)", command=self.record_action, fg_color="red")
        self.record_btn.grid(row=1, column=0, padx=10, pady=10, sticky="ew")

        self.question_entry = ctk.CTkTextbox(self.right_frame, height=80)
        self.question_entry.grid(row=2, column=0, padx=10, pady=5, sticky="ew")
        self.question_entry.insert("0.0", "Or type your question here...")

        self.ask_btn = ctk.CTkButton(self.right_frame, text="Ask a Question", command=self.ask_action, fg_color="green")
        self.ask_btn.grid(row=3, column=0, padx=10, pady=10, sticky="ew")

        self.response_area = ctk.CTkTextbox(self.right_frame, height=200)
        self.response_area.grid(row=4, column=0, padx=10, pady=10, sticky="nsew")
        self.response_area.insert("0.0", "Model response will appear here...")
        self.response_area.configure(state="disabled")

        # Initial load
        self.refresh_windows()

    def refresh_windows(self):
        windows = capture.list_windows()
        if windows:
            self.window_option_menu.configure(values=windows)
            self.window_option_menu.set(windows[0])
        else:
            self.window_option_menu.configure(values=["No windows found"])

    def capture_action(self):
        window_title = self.window_option_menu.get()
        if not window_title or window_title == "Select a window":
            return
        
        # Minimize the app to reveal the target window
        self.iconify()
        self.update() # Force update
        import time
        time.sleep(0.5) # Wait for animation

        try:
            img = capture.capture_window(window_title)
            if img:
                self.current_image = img
                # Resize for preview
                preview_img = img.copy()
                preview_img.thumbnail((400, 300))
                ctk_img = ctk.CTkImage(light_image=preview_img, dark_image=preview_img, size=preview_img.size)
                self.image_label.configure(image=ctk_img, text="")
            else:
                self.image_label.configure(text="Failed to capture window.")
        finally:
            # Restore the app
            self.deiconify()

    def record_action(self):
        self.record_btn.configure(text="Listening...", state="disabled")
        threading.Thread(target=self._record_thread).start()

    def _record_thread(self):
        text = audio.record_and_transcribe()
        self.question_entry.delete("0.0", "end")
        self.question_entry.insert("0.0", text)
        self.record_btn.configure(text="Record Question (Mic)", state="normal")

    def ask_action(self):
        if not self.current_image:
            self.update_response("Please capture a window first.")
            return
        
        question = self.question_entry.get("0.0", "end").strip()
        if not question:
            self.update_response("Please ask a question.")
            return

        self.ask_btn.configure(text="Thinking...", state="disabled")
        self.update_response("Thinking...")
        
        threading.Thread(target=self._ask_thread, args=(self.current_image, question)).start()

    def _ask_thread(self, image, question):
        response = gemini_client.ask_gemini(image, question)
        self.update_response(response)
        tts.speak_threaded(response)
        self.ask_btn.configure(text="Ask a Question", state="normal")

    def update_response(self, text):
        self.response_area.configure(state="normal")
        self.response_area.delete("0.0", "end")
        self.response_area.insert("0.0", text)
        self.response_area.configure(state="disabled")
