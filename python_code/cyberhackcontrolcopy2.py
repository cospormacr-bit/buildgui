
import tkinter as tk
import random

root = tk.Tk()
root.title("Cyber Hack Control Center")
root.geometry("750x515")
root.configure(bg="#080D1B")
root.resizable(False, False)

# NEON CYBERPUNK COLOURS
bg = "#080D1B"
panel = "#171D38"
green = "#39FF88"
blue = "#00E5FF"
red = "#FF3864"
white = "#F1F5FF"
orange = "#FFB020"
purple = "#A855F7"

# TITLE
subtitle = tk.Label(
    root,
    text="⚡ CYBER HACK CONTROL CENTER ⚡",
    font=("Consolas", 22, "bold"),
    bg=bg,
    fg=blue
)
subtitle.pack(pady=15)

# MAIN PANEL
main = tk.Frame(
    root,
    bg=panel,
    padx=20,
    pady=15,
    highlightbackground=purple,
    highlightthickness=2
)
main.pack(padx=25, pady=10, fill="both", expand=True)

# STATUS
status = tk.Label(
    main,
    text="SYSTEM STATUS: ONLINE",
    font=("Consolas", 15, "bold"),
    bg=panel,
    fg=green
)
status.pack(pady=8)

# OUTPUT
output = tk.Label(
    main,
    text="Welcome, Agent!\nChoose An Operation To Begin.",
    font=("Consolas", 12),
    bg=panel,
    fg=white,
    justify="center",
    height=5
)
output.pack(pady=10)

# PROGRESS BAR
progress = tk.Canvas(
    main,
    width=440,
    height=22,
    bg="#080D1B",
    highlightthickness=1,
    highlightbackground=blue
)
progress.pack(pady=10)

bar = progress.create_rectangle(
    0, 0, 0, 22,
    fill=green,
    outline=""
)

# SYSTEM SCAN
def scan_system():
    status.config(text="SYSTEM STATUS: SCANNING...", fg=orange)
    output.config(text="Scanning System Files...\nPlease Wait, Agent.")
    progress.coords(bar, 0, 0, 0, 22)
    root.after(50, lambda: animate_scan(0))

def animate_scan(value):
    progress.coords(bar, 0, 0, value * 4.4, 22)

    if value < 100:
        root.after(25, lambda: animate_scan(value + 1))
    else:
        status.config(text="SYSTEM STATUS: SECURE", fg=green)
        output.config(
            text="SCAN COMPLETE!\n"
                 "Threats Detected: 0\n"
                 "Firewall: Active\n"
                 "System Integrity: 100%"
        )

# FIREWALL CHECK
def check_firewall():
    status.config(text="FIREWALL: ACTIVE", fg=green)
    output.config(
        text="Firewall Inspection Complete.\n"
             "Incoming Connections: Monitored\n"
             "Protection Level: Maximum"
    )

# GENERATE CODE
def generate_code():
    codes = [
        "CONTROL UNLOCKED: NODE 07",
        "ENCRYPTION KEY: X9-ALPHA",
        "NETWORK ACTIVENESS: ONLINE",
        "SECURE CONNECTION: ACTIVE",
        "FIREWALL SHIELD: ENABLED",
        "DATA UNLOCKED: VERIFIED"
    ]

    status.config(text="SYSTEM STATUS: ACTIVE", fg=blue)
    output.config(
        text=">> " + random.choice(codes) +
             "\n>> " + random.choice(codes) +
             "\n>> Operation completed successfully."
    )

# EMERGENCY LOCK
def emergency_lock():
    status.config(text="IMMEDIATE LOCKDOWN!", fg=red)
    output.config(
        text="LOCKDOWN ACTIVATED!\n"
             "All Simulated Access Points Locked.\n"
             "Press RESET To Restore Dashboard."
    )

# RESET
def reset_system():
    status.config(text="SYSTEM STATUS: ONLINE", fg=green)
    output.config(
        text="Welcome, Agent!\nChoose An Action To Start."
    )
    progress.coords(bar, 0, 0, 0, 22)

# BUTTONS
buttons = tk.Frame(main, bg=panel)
buttons.pack(pady=15)

def make_button(text, command, color):
    return tk.Button(
        buttons,
        text=text,
        command=command,
        font=("Consolas", 10, "bold"),
        bg="#101A30",
        fg=color,
        activebackground=color,
        activeforeground=bg,
        relief="flat",
        width=19,
        pady=9,
        cursor="hand2",
        bd=0,
        highlightthickness=1,
        highlightbackground=color
    )

make_button(
    "SYSTEM SCAN", scan_system, green
).grid(row=0, column=0, padx=8, pady=7)

make_button(
    "FIREWALL CHECK", check_firewall, blue
).grid(row=0, column=1, padx=8, pady=7)

make_button(
    "GENERATE CODE", generate_code, purple
).grid(row=1, column=0, padx=8, pady=7)

make_button(
    "EMERGENCY LOCK", emergency_lock, red
).grid(row=1, column=1, padx=8, pady=7)

make_button(
    "RESET SYSTEM", reset_system, white
).grid(row=2, column=0, columnspan=2, pady=7)

root.mainloop()
