import tkinter as tk

class CountdownApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Doubling Timer")

        self.time_limit = 30
        self.remaining = self.time_limit
        self.counter = 0
        self.running = False

        # UI
        self.timer_label = tk.Label(root, text="30", font=("Arial", 48))
        self.timer_label.pack(pady=20)

        self.counter_label = tk.Label(root, text="Constitution Gained: 0", font=("Arial", 20))
        self.counter_label.pack()

        self.start_button = tk.Button(root, text="Start", command=self.start)
        self.start_button.pack(pady=10)

    def start(self):
        if not self.running:
            self.running = True
            self.count_down()

    def count_down(self):
        if self.remaining > 0:
            self.timer_label.config(text=str(self.remaining))
            self.remaining -= 1
            # call again after 1 second
            self.root.after(1000, self.count_down)
        else:
            # timer completed
            self.counter += 1
            self.counter_label.config(text=f"Constitution Gained: {self.counter}")

            # double the time
            self.time_limit *= 2
            self.remaining = self.time_limit
            self.timer_label.config(text=str(self.remaining))

            # restart automatically
            self.root.after(1000, self.count_down)

root = tk.Tk()
app = CountdownApp(root)
root.mainloop()
