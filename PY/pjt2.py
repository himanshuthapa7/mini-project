import tkinter as tk
import requests
import threading
import time

API_URL = "http://127.0.0.1:5000/get_light"

class TrafficLightGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Traffic Light Control System")
        self.root.geometry("300x500")

        self.canvas = tk.Canvas(root, width=200, height=400, bg='black')
        self.canvas.pack(pady=20)

        # Draw lights
        self.red = self.canvas.create_oval(50, 50, 150, 150, fill="grey")
        self.yellow = self.canvas.create_oval(50, 170, 150, 270, fill="grey")
        self.green = self.canvas.create_oval(50, 290, 150, 390, fill="grey")

        # Buttons
        tk.Button(root, text="Auto Mode", command=self.auto_mode).pack(pady=5)
        tk.Button(root, text="Manual Red", command=lambda: self.set_light("RED")).pack()
        tk.Button(root, text="Manual Yellow", command=lambda: self.set_light("YELLOW")).pack()
        tk.Button(root, text="Manual Green", command=lambda: self.set_light("GREEN")).pack()

        self.running = False

        # Start API polling
        threading.Thread(target=self.poll_api, daemon=True).start()

    def update_light(self, color):
        self.canvas.itemconfig(self.red, fill="red" if color == "RED" else "grey")
        self.canvas.itemconfig(self.yellow, fill="yellow" if color == "YELLOW" else "grey")
        self.canvas.itemconfig(self.green, fill="green" if color == "GREEN" else "grey")

    def set_light(self, color):
        requests.post("http://127.0.0.1:5000/set_light", json={"light": color})

    def auto_mode(self):
        if not self.running:
            self.running = True
            threading.Thread(target=self.run_auto, daemon=True).start()

    def run_auto(self):
        while self.running:
            for light in ["RED", "GREEN", "YELLOW"]:
                self.set_light(light)
                time.sleep(3)

    def poll_api(self):
        while True:
            try:
                res = requests.get(API_URL).json()
                self.update_light(res['light'])
            except:
                pass
            time.sleep(1)

if __name__ == "__main__":
    root = tk.Tk()
    app = TrafficLightGUI(root)
    root.mainloop()
    