import tkinter as tk

from .ui import StopwatchUI


def main():
    root = tk.Tk()

    StopwatchUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()
