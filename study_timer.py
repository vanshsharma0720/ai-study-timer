import tkinter as tk
from tkinter import messagebox
import time
import threading
import pandas as pd
from emotion_detector import detect_emotion
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

running = False
emotion_log = []
bad_emotion_count = 0
BAD_EMOTIONS = {"sad", "angry", "fear", "disgust ", "frustrated", "tired", "exhausted", "worried"}  

def update_timer():
    global running, bad_emotion_count
    start = time.time()
    session_duration = 25 * 60  # 25 minutes

    while running and (time.time() - start) < session_duration:
        mins, secs = divmod(int(time.time() - start), 60)
        timer_display.config(text=f"{mins:02}:{secs:02}")
        time.sleep(1)

        # Every 15 seconds, log emotion
        if int(time.time() - start) % 15 == 0:
            emotion = detect_emotion()
            timestamp = time.strftime('%H:%M:%S')
            emotion_log.append((timestamp, emotion))
            print(f"{timestamp}: {emotion}")

            # Check for bad emotions
            if emotion in BAD_EMOTIONS:
                bad_emotion_count += 1
                print(f"Bad emotion detected ({emotion}) — Count: {bad_emotion_count}")
                if bad_emotion_count >= 3:
                    running = False
                    timer_display.config(text="00:00")
                    messagebox.showwarning("Take a Break", "Detected 3 negative emotions.\nConsider taking a break.")
                    show_emotion_summary()
                    return

    running = False
    timer_display.config(text="00:00")
    if bad_emotion_count < 3:  # Only show this if session ends normally
        messagebox.showinfo("Session Complete", "Time's up!")
        show_emotion_summary()

def start_timer():
    global running, bad_emotion_count
    if not running:
        running = True
        bad_emotion_count = 0  # Reset count on new session
        threading.Thread(target=update_timer).start()

def stop_timer():
    global running
    running = False

def show_emotion_summary():
    df = pd.DataFrame(emotion_log, columns=['Time', 'Emotion'])
    df.to_csv("emotion_log.csv", index=False)

    counts = df['Emotion'].value_counts()
    plt.figure(figsize=(6,4))
    counts.plot(kind='bar', color='royalblue')
    plt.title("Emotion Summary")
    plt.ylabel("Count")
    plt.gca().yaxis.set_major_locator(ticker.MultipleLocator(1))
    plt.show()

# GUI
root = tk.Tk()
root.title("AI Study Timer")

timer_display = tk.Label(root, text="00:00", font=("Ubuntu", 48))
timer_display.pack(pady=20)

start_btn = tk.Button(root, text="Start", command=start_timer, width=10)
start_btn.pack(pady=5)

stop_btn = tk.Button(root, text="Stop", command=stop_timer, width=10)
stop_btn.pack(pady=5)

root.mainloop()


