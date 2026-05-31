import tkinter as tk
from tkinter import scrolledtext
from PIL import Image, ImageTk
import pyttsx3
import speech_recognition as sr
import random
import webbrowser
import datetime
import speedtest
from plyer import notification
import pyautogui
import wikipedia
import os
import time
import threading

# ========== Voice Engine ==========
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty("rate", 170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# ========== Command Logic ==========
def update_status(text):
    output_display.config(state=tk.NORMAL)
    output_display.insert(tk.END, f"{text}\n")
    output_display.see(tk.END)
    output_display.config(state=tk.DISABLED)

def command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        update_status("🎧 Listening...")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            content = r.recognize_google(audio, language='en-in')
            update_status("🗣️ You said: " + content)
            live_command_label.config(text="🗣️ " + content)
            return content.lower()
        except sr.WaitTimeoutError:
            update_status("⌛ Listening timed out.")
        except sr.UnknownValueError:
            update_status("❌ Could not understand.")
        except:
            update_status("⚠️ Mic error. Try again.")
        return ""

def process_command(request):
    if "__main__" == __name__:
        while True:
            request = command().lower()
            if "hello" in request:
                speak("welcome , how can i help you ")
            elif "go to sleep" in request or "stop " in request:
                speak("Ok , You can me call anytime")
                break
            elif "jarvis" in request:
                speak("welcome , how are you ")
            elif "hi" in request:
                speak("welcome , how are you ")
            elif "i am fine" in request:
                speak("that's great, ")
            elif "how are you" in request:
                speak("Perfect, sir")
            elif "thanks" in request:
                speak("you are welcome,")
                exit()
            elif "play music" in request:
                speak("playing music ")
                song = random.randint(1, 3)
                if song == 1:
                    webbrowser.open("https://youtu.be/n-hK4QRGQe0?si=cqmnnwQHS3BMpzdT")
                elif song == 2:
                    webbrowser.open("https://youtu.be/GhQxrCrVSyw?si=QM6MOL8eU4FWYXir")
                elif song == 3:
                    webbrowser.open("https://youtu.be/ffpzax1PDN0?si=VnG1MfLt0o9GiIyc")
            elif "say time" in request:
                now_time = datetime.datetime.now().strftime("%H:%M")
                speak("current time is " + str(now_time))
            elif "say date" in request:
                now_time = datetime.datetime.now().strftime("%d:%m")
                speak("today date  is " + str(now_time))
            elif "new task " in request:
                task = request.replace("new task ", "")
                task = task.strip()  # remove the wide space
                if task != "":
                    speak("Adding a task " + task)
                    with open("todo.txt", "a") as file:
                        file.write(task + "\n")
            elif "speak task" in request:
                with open("todo.txt", "r") as file:
                    speak(" work we have to do today is :" + file.read())
            elif "show work" in request:
                with open("todo.txt", "r") as file:
                    tasks = file.read()
                notification.notify(
                    title=" today work",
                    message=tasks
                )
            elif "take screenshot" in request:
                myScreenshot = pyautogui.screenshot()
                file_name = str(time.time()) + ".png"
                myScreenshot.save(file_name)
                speak("screenshot captured check it  ")
            elif "open files " in request or "open file explorer" in request:
                request = request.replace("open", "")
                speak("Opening File Explorer")
                os.startfile("explorer.exe")
            elif "open" in request:
                request = request.replace("open", "")
                pyautogui.press("super")
                pyautogui.typewrite(request)
                pyautogui.sleep(2)
                pyautogui.press("enter")
            elif "click my photo" in request:
                pyautogui.press("super")
                pyautogui.typewrite("camera")
                pyautogui.press("enter")
                pyautogui.sleep(2)
                speak("SMILE")
                pyautogui.press("enter")
            elif "close" in request or "close app" in request:
                pyautogui.hotkey("ctrl", "w")
                speak("recent window close ")

            elif "google" in request:
                from search import searchGoogle
                searchGoogle(request)
            elif "youtube" in request:
                from search import searchYoutube
                searchYoutube(request)
            elif "pause" in request:
                pyautogui.press("k")
                speak("video paused")
            elif "play" in request:
                pyautogui.press("k")
                speak("video played")
            elif "mute" in request:
                pyautogui.press("m")
                speak("video muted")
            elif "unmute" in request:
                pyautogui.press("m")
                speak("video unmuted")
            elif "wikipedia" in request:
                from search import searchWikipedia
                searchWikipedia(request)
            elif "shutdown the system" in request:
                speak("Are You sure you want to shutdown")
                shutdown = input("Do you wish to shutdown your computer? (yes/no)")
                if shutdown == "yes":
                    os.system("shutdown /s /t 1")

                elif shutdown == "no":
                    break
            elif "change password" in request:
                speak("What's the new password")
                new_pw = input("Enter the new password\n")
                new_password = open("password.txt", "w")
                new_password.write(new_pw)
                new_password.close()
                speak("Done sir")
                speak(f"Your new password is{new_pw}")
            elif "internet speed" in request:
                wifi = speedtest.Speedtest()
                upload_net = wifi.upload() / 1048576  # Megabyte = 1024*1024 Bytes
                download_net = wifi.download() / 1048576
                print("Wifi Upload Speed is", upload_net)
                print("Wifi download speed is ", download_net)
                speak(f"Wifi download speed is {download_net}")
                speak(f"Wifi Upload speed is {upload_net}")

# ========== Mic Control ==========
listening = False
listening_thread = None

def mic_toggle():
    global listening, listening_thread
    if not listening:
        listening = True
        mic_button.config(text="🛑 Stop Listening", bg="#ff1744")
        listening_thread = threading.Thread(target=mic_loop)
        listening_thread.start()
    else:
        listening = False
        mic_button.config(text="🎤 Start Listening", bg="#00e676")
        update_status("🛑 Stopped listening.")

def mic_loop():
    while listening:
        request = command()
        if request:
            process_command(request)

# ========== Password Screen ==========
def password_screen():
    attempts = [0]

    def check_password():
        entered_pw = password_entry.get()
        with open("password.txt", "r") as pw_file:
            correct_pw = pw_file.read().strip()
        if entered_pw == correct_pw:
            pw_window.destroy()
        else:
            attempts[0] += 1
            if attempts[0] >= 3:
                pw_window.destroy()
                exit()
            error_label.config(text=f"❌ Incorrect password. Attempts left: {3 - attempts[0]}")

    def toggle_password():
        password_entry.config(show="" if show_var.get() else "*")

    pw_window = tk.Tk()
    pw_window.title("🔐 Jarvis Password")
    pw_window.geometry("400x250")
    pw_window.configure(bg="#2c3e50")
    pw_window.resizable(False, False)

    tk.Label(pw_window, text="Enter Password to open Jarvis", font=("Segoe UI", 14),
             bg="#2c3e50", fg="white").pack(pady=(20, 10))

    password_entry = tk.Entry(pw_window, show="*", font=("Segoe UI", 14), width=25)
    password_entry.pack(pady=5)

    show_var = tk.BooleanVar()
    show_checkbox = tk.Checkbutton(pw_window, text="Show Password", variable=show_var,
                                   command=toggle_password, bg="#2c3e50", fg="white",
                                   font=("Segoe UI", 10), selectcolor="#2c3e50")
    show_checkbox.pack()

    error_label = tk.Label(pw_window, text="", font=("Segoe UI", 10), fg="red", bg="#2c3e50")
    error_label.pack(pady=5)

    tk.Button(pw_window, text="Submit", font=("Segoe UI", 12), bg="#27ae60", fg="white",
              padx=20, pady=5, command=check_password).pack(pady=10)

    pw_window.mainloop()

# ========== Start App ==========
password_screen()

root = tk.Tk()
root.title("🤖 Jarvis AI Assistant")
root.attributes("-fullscreen", True)

# === Load Background ===
bg_image = Image.open("bg.jpeg")
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
bg_image = bg_image.resize((screen_width, screen_height), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)

canvas = tk.Canvas(root, width=screen_width, height=screen_height)
canvas.pack(fill="both", expand=True)
canvas.create_image(0, 0, image=bg_photo, anchor="nw")

# === Title ===
title = tk.Label(root, text="🤖 JARVIS personal Assistant", font=("Segoe UI", 30, "bold"),
                 bg="#000000", fg="#00ffc4")
canvas.create_window(screen_width // 2, 80, window=title)

# === Live Command Display Label ===
live_command_label = tk.Label(
    root, text="", font=("Segoe UI", 20, "bold"),
    bg="#000000", fg="#00ffcc", wraplength=screen_width - 200
)
canvas.create_window(screen_width // 2, 300, window=live_command_label)

# === Mic Button ===
mic_button = tk.Button(
    root,
    text="🎤 click me ",
    font=("Segoe UI", 18, "bold"),
    bg="#00e676", fg="#0d0d0d",
    activebackground="#00c853", activeforeground="white",
    padx=30, pady=12,
    relief="flat", bd=0,
    command=mic_toggle
)
canvas.create_window(screen_width // 2, 180, window=mic_button)

# === Output Box ===
output_display = scrolledtext.ScrolledText(
    root, wrap=tk.WORD, font=("Consolas", 14),
    width=90, height=20, bg="#000000", fg="#00ffcc", insertbackground="#ffffff"
)
output_display.config(state=tk.DISABLED)
canvas.create_window(screen_width // 2, 570, window=output_display)

# === Exit Button ===
exit_button = tk.Button(root, text="❌ Exit", font=("Segoe UI", 12), command=root.destroy,
                        bg="red", fg="white")
canvas.create_window(screen_width - 70, 30, window=exit_button)

root.mainloop()
