import tkinter as tk
from tkinter import filedialog, messagebox
import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import datetime
import os

# Create recordings folder if not exists
if not os.path.exists("recordings"):
    os.makedirs("recordings")

fs = 44100  # Sample rate


def save_text():
    text = text_area.get("1.0", tk.END).strip()
    if text:
        filename = filedialog.asksaveasfilename(defaultextension=".txt",
                                                filetypes=[("Text Files", "*.txt")])
        if filename:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(text)
            messagebox.showinfo("Saved", f"Text note saved at {filename}")
    else:
        messagebox.showwarning("Empty", "No text to save!")


def record_voice():
    try:
        duration = 5  # seconds
        messagebox.showinfo("Recording", f"Recording for {duration} seconds...")
        recording = sd.rec(int(duration * fs), samplerate=fs, channels=2)
        sd.wait()

        filename = f"recordings/voice_note_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
        write(filename, fs, recording)

        messagebox.showinfo("Saved", f"Voice note saved at {filename}")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def voice_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        messagebox.showinfo("Speak", "Recording... Speak now")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language="en-US")
        text_area.insert(tk.END, f"\nVoice Note: {text}\n")
    except sr.UnknownValueError:
        messagebox.showerror("Error", "Could not understand audio")
    except sr.RequestError as e:
        messagebox.showerror("API Error", f"Speech service unavailable: {e}")


# GUI Setup
root = tk.Tk()
root.title("🎙️ Voice NotePad")
root.geometry("600x400")

text_area = tk.Text(root, wrap="word", width=70, height=20)
text_area.pack(padx=10, pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="💾 Save Text", command=save_text, width=15).grid(row=0, column=0, padx=5, pady=5)
tk.Button(frame, text="🎤 Record Voice", command=record_voice, width=15).grid(row=0, column=1, padx=5, pady=5)
tk.Button(frame, text="🗣️ Voice → Text", command=voice_to_text, width=15).grid(row=0, column=2, padx=5, pady=5)

root.mainloop()
