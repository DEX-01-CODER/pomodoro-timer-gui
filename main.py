from tkinter import *  # type: ignore
import math
from pathlib import Path

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None

BASE_DIR = Path(__file__).parent.resolve()

# ---------------------------- TIMER RESET ------------------------------- #

def reset_timer():
    global timer, reps
    if timer is not None:
        try:
            window.after_cancel(timer)  # cancel scheduled callback if exists
        except Exception:
            pass
        timer = None
    canvas.itemconfig(timer_text, text="00:00")
    timer_label.config(text="Timer", font=(FONT_NAME, 40, "normal"), fg=GREEN, bg=YELLOW)
    checkmark_label.config(text="")
    sessions_label.config(text="Sessions: 0")
    reps = 0
    # Re-enable Start button when fully reset
    start_button.config(state=NORMAL)


# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps, timer
    # Prevent multiple concurrent timers
    if timer is not None:
        return
    # Disable start to avoid re-triggering while running
    start_button.config(state=DISABLED)

    reps += 1
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps % 8 == 0:
        count_down(long_break_sec)
        timer_label.config(text="Break", font=(FONT_NAME, 40, "normal"), fg=RED, bg=YELLOW)
    elif reps % 2 == 0:
        count_down(short_break_sec)
        timer_label.config(text="Break", font=(FONT_NAME, 40, "normal"), fg=PINK, bg=YELLOW)
    else:
        count_down(work_sec)
        timer_label.config(text="Work", font=(FONT_NAME, 40, "normal"), fg=GREEN, bg=YELLOW)


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    global timer
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        timer = window.after(1000, count_down, count - 1)
    else:
        # A cycle finished; clear timer id to allow next start
        timer = None
        # Update checkmarks and sessions count
        marks = ""
        work_sessions = math.floor(reps / 2)
        for _ in range(work_sessions):
            marks += "✔️"
        checkmark_label.config(text=marks)
        sessions_label.config(text=f"Sessions: {work_sessions}")
        # Auto-start the next interval
        start_timer()


# ---------------------------- UI SETUP ------------------------------- #

# window_setup
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)


#Canvas setup
canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
try:
    tomato_path = BASE_DIR / "tomato.png"
    tomato_img = PhotoImage(file=str(tomato_path))
    canvas.create_image(100, 112, image=tomato_img)
except Exception:
    # Fallback: draw a simple circle if the asset is missing
    canvas.create_oval(60, 60, 140, 140, fill=RED, width=0)
timer_text = canvas.create_text(100,130, text="00:00", font=(FONT_NAME, 35, "bold"))
canvas.grid(row=2, column=2)

# Timer Label
timer_label = Label(text="Timer", font=(FONT_NAME, 40, "normal"), fg=GREEN, bg=YELLOW)
timer_label.grid(row=1,column=2)

# Start button and Reset button
start_button = Button(
    text="Start",
    highlightthickness=0,
    highlightbackground=YELLOW,  # match your bg color
    bd=0,                           # remove border
    bg=YELLOW,
    command=start_timer
)
start_button.grid(row=3, column=1)

reset_button = Button(
    text="Reset",
    highlightthickness=0,
    highlightbackground=YELLOW,
    bd=0,
    bg=YELLOW,
    command=reset_timer
)
reset_button.grid(row=3, column=3)

# Checkmark label
checkmark_label = Label(text="", fg=GREEN, bg=YELLOW)
checkmark_label.grid(row=4, column=2)

sessions_label = Label(text="Sessions: 0", fg=GREEN, bg=YELLOW)
sessions_label.grid(row=5, column=2)


# Keyboard shortcuts
window.bind("<space>", lambda e: start_timer())
window.bind("r", lambda e: reset_timer())
window.bind("R", lambda e: reset_timer())



window.mainloop()
