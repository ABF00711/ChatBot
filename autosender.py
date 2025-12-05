import tkinter as tk
from tkinter import messagebox
import pyautogui
import time
import threading
import keyboard
import pygetwindow as gw

running = False   # global flag
selected_window = None


def automation_loop(messages, delay, window_title):
    global running
    time.sleep(2)  # small delay before starting

    while running:
        # Check active window
        try:
            active = gw.getActiveWindow()
            if active and window_title.lower() not in active.title.lower():
                time.sleep(0.2)
                continue
        except:
            pass

        for msg in messages:
            if not running:
                break

            pyautogui.typewrite(msg)
            pyautogui.press("enter")
            time.sleep(delay)


def start_bot():
    global running, selected_window

    if running:
        messagebox.showinfo("Info", "Bot is already running.")
        return

    message_text = text_box.get("1.0", tk.END).strip()
    if not message_text:
        messagebox.showwarning("Warning", "Message list is empty.")
        return

    messages = [m.strip() for m in message_text.split("\n") if m.strip()]
    delay = float(delay_entry.get())

    running = True

    # store selected window
    selected_window = window_entry.get().strip()
    if not selected_window:
        messagebox.showwarning("Warning", "Please enter a target window title.")
        running = False
        return

    threading.Thread(target=automation_loop, args=(messages, delay, selected_window), daemon=True).start()
    status_label.config(text="Status: RUNNING")


def stop_bot():
    global running
    running = False
    status_label.config(text="Status: STOPPED")


def bind_hotkeys():
    keyboard.add_hotkey("F8", start_bot)
    keyboard.add_hotkey("F9", stop_bot)


# GUI
root = tk.Tk()
root.title("Desktop Chat AutoSender Bot")
root.geometry("450x500")

tk.Label(root, text="Target Window Title (must match chat app)").pack()
window_entry = tk.Entry(root, width=50)
window_entry.pack()

tk.Label(root, text="Message List (each line = one message):").pack()
text_box = tk.Text(root, height=10, width=50)
text_box.pack()

tk.Label(root, text="Delay between messages (seconds):").pack()
delay_entry = tk.Entry(root, width=10)
delay_entry.insert(0, "1")
delay_entry.pack()

start_btn = tk.Button(root, text="START (F8)", command=start_bot, bg="lightgreen")
start_btn.pack(pady=5)

stop_btn = tk.Button(root, text="STOP (F9)", command=stop_bot, bg="tomato")
stop_btn.pack(pady=5)

status_label = tk.Label(root, text="Status: STOPPED", fg="blue")
status_label.pack(pady=10)

tk.Label(root, text="Hotkeys: Press F8 to Start, F9 to Stop").pack(pady=10)

bind_hotkeys()

root.mainloop()
