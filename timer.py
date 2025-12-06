import tkinter as tk
from plyer import notification

class CountdownApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Doubling Timer")

        self.time_limit = 30
        self.remaining = self.time_limit
        self.counter = 0
        self.running = False
        self.total = 0

        # UI
        self.total_timer_label = tk.Label(root, text="00:00", font=("Arial", 48))
        self.total_timer_label.pack(pady=20)

        self.timer_label = tk.Label(root, text="00:30", font=("Arial", 48))
        self.timer_label.pack(pady=20)

        self.counter_label = tk.Label(root, text="Constitution Gained: 0", font=("Arial", 20))
        self.counter_label.pack()

        self.start_button = tk.Button(root, text="Start", command=self.start)
        self.start_button.pack(pady=10)

    def formatter(self, time):
        minutes = time // 60
        seconds = time % 60
        return f"{minutes:02d}:{seconds:02d}"
    
    def count_up(self):
        self.total += 1
        self.total_timer_label.config(text=self.formatter(self.total))

    def start(self):
        if not self.running:
            self.running = True
            self.count_down()

    def count_down(self):
        if self.remaining > 0:
            self.timer_label.config(text=self.formatter(self.remaining))
            self.remaining -= 1
            self.count_up()
            # call again after 1 second (1000ms)
            self.root.after(1000, self.count_down)
        else:
            # --- Timer Completed Logic ---
            self.counter += 1
            self.counter_label.config(text=f"Constitution Gained: {self.counter}")
            
            # Send Notification
            notification.notify(
                title="Timer Finished!",
                message=f"Cycle {self.counter} completed.\nConstitution +1",
                timeout=5  # Notification stays for 5 seconds
            )

            # Double the time
            self.time_limit *= 2
            self.remaining = self.time_limit
            
            # Update label immediately to show new time
            self.timer_label.config(text=self.formatter(self.remaining))
            self.count_up()

            # Restart loop after 1 second
            self.root.after(1000, self.count_down)

if __name__ == "__main__":
    root = tk.Tk()
    app = CountdownApp(root)
    root.mainloop()