
import tkinter as tk
import random

root = tk.Tk()
root.title("Cyber Hack Control Center")
root.geometry("750x500")
root.configure(bg="#020202")
root.resizable(False, False)

bg="#000103"
panel = "#8E3EE9"
green = "#eeff00"
blue = "#68fd5a"
red = "#ff416c"
white = "#009dff"
orange = "#ff9e0d"

subtitle = tk.Label(
    root,
    text="⚡ Cyber Hack Control Center ⚡",
    font=("Consolas", 22, "bold"),
    bg=bg,
    fg=green
)
subtitle.pack()

main = tk.Frame(root, bg=panel, padx=20, pady=15)
main.pack(padx=25, pady=20, fill="both", expand=True)

status = tk.Label(
    main,
    text="System Status: Online",
    font=("Consolas", 15, "bold"),
    bg=panel,
    fg=blue
)
status.pack(pady=8)

output = tk.Label(
    main,
    text="Welcome, Agent! Choose An Operation To Begin.",
    font=("Lato", 12),
    bg=panel,
    fg=green,
    justify="left",
    height=5
)
output.pack(pady=10)

progress = tk.Canvas(
    main,
    width=440,
    height=22,
    bg="#020811",
    highlightthickness=1,
    highlightbackground=blue
)
progress.pack(pady=10)

bar = progress.create_rectangle(
    0, 0, 0, 22,
    fill=green,
    outline=""
)

def scan_system():
    status.config(text="System Status: Scanning...", fg=blue)
    output.config(text="Scanning System Files...Please Wait, Agent.")
    progress.coords(bar, 0, 0, 0, 22)
    root.after(50, lambda: animate_scan(0))

def animate_scan(value):
    progress.coords(bar, 0, 0, value * 4.4, 22)

    if value < 100:
        root.after(25, lambda: animate_scan(value + 1))
    else:
        status.config(text="System Status: Secure", fg=green)
        output.config(
            text="Scan Complete!\n"
                 "Threats Detected: 0\n"
                 "Firewall: Active\n"
                 "System Integrity: 100%"
        )

def check_firewall():
    status.config(text="Firewall: Active", fg=green)
    output.config(
        text="Firewall Inspection Complete.\n"
             "Incoming Connections: Monitored\n"
             "Protection Level: Maximum"
    )

def generate_code():
    codes = [
        "CONTROL UNLOCKED: NODE 07",
        "ENCRIPTION KEY: X9-ALPHA",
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

def emergency_lock():
    status.config(text="IMMEDIATE LOCKDOWN!", fg=red)
    output.config(
        text="LOCKDOWN ACTIVATED!\n"
             "All Simulated Access Points Locked.\n"
             "Press RESET To Restore The Dashboard."
    )

def reset_system():
    status.config(text="SYSTEM STATUS: ONLINE", fg=green)
    output.config(
        text="Welcome, Agent!\nChoose A Action To Start."
    )
    progress.coords(bar, 0, 0, 0, 22)

buttons = tk.Frame(main, bg=panel)
buttons.pack(pady=15)

def make_button(text, command, color):
    return tk.Button(
        buttons,
        text=text,
        command=command,
        font=("Consolas", 10, "bold"),
        bg="#07111f",
        fg=color,
        activebackground=color,
        activeforeground=bg,
        relief="flat",
        width=17,
        pady=8,
        cursor="hand2"
    )

make_button("SYSTEM SCAN", scan_system, green).grid(
    row=0, column=0, padx=6, pady=6
)
make_button("FIREWALL CHECK", check_firewall, blue).grid(
    row=0, column=1, padx=6, pady=6
)
make_button("GENERATE CODE", generate_code, green).grid(
    row=1, column=0, padx=6, pady=6
)
make_button("EMERGENCY LOCK", emergency_lock, red).grid(
    row=1, column=1, padx=6, pady=6
)
make_button("RESET SYSTEM", reset_system, white).grid(
    row=2, column=0, columnspan=2, pady=6
)

root.mainloop()