import random
import time
import tkinter as tk

WORDS = (
    "the be to of and a in that have it for not on with he as you do at this but his by "
    "from they we say her she or an will my one all would there their what so up out if "
    "about who get which go me when make can like time no just him know take people into "
    "year your good some could them see other than then now look only come its over think "
    "also back after use two how our work first well way even new want because any these "
    "give day most us python code window screen button pixel camera signal network logic "
    "keyboard random string number value function loop class object system data light"
).split()

MODES = (15,50, 60)
WORD_COUNT = 150
TICK_MS = 100

THEME = {
    "bg": "#1e1f26",
    "panel": "#2a2c36",
    "pending": "#6c6f7d",
    "correct": "#7ee787",
    "wrond_fg": "#ff8b72",
    "wrong_bg": "#4a2427",
    "accent": "#f2cc60",
    "text": "#e6e6e6",
    }
FONT_TEXT = ("Consolas", 20)
FONT_UI = ("Segeo UI", 22, "bold")
FONT_STAT = ("Segeo UI", 22, "bold")

class TypingTest:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.duration = MODES[1]
        self.best_wpm = 0.0
        self.after_id = None
        self._build_ui()
        self.reset()