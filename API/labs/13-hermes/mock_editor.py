"""A disposable GUI target. Both buttons change only the label in this window."""
import tkinter as tk
from tkinter import ttk


def main():
    win = tk.Tk()
    win.title("Lab 13 practice editor")
    win.geometry("610x270")
    frame = ttk.Frame(win, padding=30)
    frame.pack(fill="both", expand=True)
    status = tk.StringVar(value="Your draft has unsaved changes.")
    ttk.Label(frame, text="Save changes?", font=("TkDefaultFont", 18, "bold")).pack(anchor="w")
    ttk.Label(frame, textvariable=status, wraplength=510, font=("TkDefaultFont", 13)).pack(
        anchor="w", pady=18)
    controls = ttk.Frame(frame)
    controls.pack(anchor="e", pady=15)
    for label, message in [("Cancel", "Mock edit resumed."), ("Save", "Mock draft saved.")]:
        ttk.Button(controls, text=label, command=lambda m=message: status.set(m)).pack(
            side="left", padx=9, ipadx=12, ipady=7)
    ttk.Button(frame, text="Reset exercise",
               command=lambda: status.set("Your draft has unsaved changes.")).pack(anchor="w")
    win.mainloop()


if __name__ == '__main__':
    main()
