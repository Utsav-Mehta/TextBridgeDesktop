# TextBridge Desktop

This is a Python desktop project, TextBridge, that allows you to share a specific window from your screen, ask questions about it using your voice, and receive intelligent answers powered by Google's Gemini 2.0 Flash model. The application also reads the answers aloud using Text-to-Speech (TTS).

## Features

*   **Window Capture**: Select and capture any open window on your desktop.
*   **Visual QA**: Uses Gemini 2.0 Flash to analyze the captured window image.
*   **Voice Input**: Ask questions naturally using your microphone.
*   **Text-to-Speech**: Listens to the AI's response spoken aloud.
*   **Modern GUI**: Built with CustomTkinter for a clean, dark-mode interface.

## Project Structure

The codebase is organized into modular components:

*   **`main.py`**: The entry point of the application. It initializes the `App` class from `gui.py` and starts the main event loop.
*   **`gui.py`**: Contains the main application logic and UI layout using `customtkinter`. It manages the interaction between the user, the capture module, audio module, and Gemini client.
*   **`capture.py`**: Handles window enumeration and screen capturing. It uses `mss` for efficient screenshots and `pygetwindow` for window management and coordinate mapping.
*   **`audio.py`**: Manages audio recording and speech-to-text transcription using `speech_recognition` (Google Web Speech API).
*   **`gemini_client.py`**: Handles communication with the Google Gemini API. It constructs the request with the image and text prompt.
    *   *Configuration*: You must set your API key in this file.
*   **`tts.py`**: Provides Text-to-Speech functionality using `pyttsx3`, allowing the app to speak the AI's responses.
*   **`test_audio.py`**: A utility script to list available microphones and test audio recording functionality independently of the main GUI.
*   **`requirements.txt`**: Lists all Python dependencies required to run the project.

## Setup & Installation

1.  **Install Dependencies**:
    Ensure you have Python installed, then run:
    ```bash
    pip install -r requirements.txt
    ```
    *Note: On some systems, you may need additional system-level dependencies for `pyaudio` (used by `speech_recognition`).*

2.  **Configure API Key**:
    Open `gemini_client.py` and replace the placeholder with your actual Google Gemini API key:
    ```python
    genai.configure(api_key="YOUR_ACTUAL_API_KEY")
    ```

## Usage

1.  Run the application:
    ```bash
    python main.py
    ```
2.  **Select a Window**: Use the dropdown menu on the left to select the window you want to ask questions about. Click "Refresh Windows" if your window isn't listed.
3.  **Capture**: Click "Share Window (Capture)" to take a snapshot of the selected window.
4.  **Ask a Question**:
    *   **Voice**: Click "Record Question (Mic)", speak your question, and wait for it to be transcribed.
    *   **Text**: Alternatively, type your question in the text box.
5.  **Get Answer**: Click "Ask a Question". The app will send the image and text to Gemini, display the response, and read it aloud.

## Requirements

*   Python 3.x
*   Google Gemini API Key
*   Microphone
*   Speakers (for TTS)
