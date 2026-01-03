import tkinter as tk

class Arkanoid:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Arkanoid Pro")
        
        self.canvas = tk.Canvas(root, width=400, height=400, bg="#1a1a1a")
        self.canvas.pack()

        self.ball_speed = [3, -3]
        self.score = 0
        self.bricks = []

        self.paddle = self.canvas.create_rectangle(150, 380, 250, 390, fill="cyan")
        self.ball = self.canvas.create_oval(190, 250, 210, 270, fill="yellow")
        self.score_text = self.canvas.create_text(50, 20, text=f"Score: {self.score}", fill="white")

        self.create_bricks()
  
        self.canvas.bind_all('<KeyPress-Left>', self.move_left)
        self.canvas.bind_all('<KeyPress-Right>', self.move_right)
        
        self.play()

    def create_bricks(self):
        colors = ["red", "orange", "yellow", "green", "blue"]
        for r in range(5):
            for c in range(5):
                b = self.canvas.create_rectangle(c*80+2, r*20+40, c*80+78, r*20+55, fill=colors[r])
                self.bricks.append(b)

    def move_left(self, e):
        if self.canvas.coords(self.paddle)[0] > 0:
            self.canvas.move(self.paddle, -25, 0)

    def move_right(self, e):
        if self.canvas.coords(self.paddle)[2] < 400:
            self.canvas.move(self.paddle, 25, 0)

    def play(self):
        self.canvas.move(self.ball, self.ball_speed[0], self.ball_speed[1])
        pos = self.canvas.coords(self.ball)

        if pos[0] <= 0 or pos[2] >= 400: self.ball_speed[0] *= -1
        if pos[1] <= 0: self.ball_speed[1] *= -1

        if len(self.canvas.find_overlapping(*self.canvas.coords(self.paddle))) > 1:
            self.ball_speed[1] = -abs(self.ball_speed[1])

        for b in self.bricks:
            if self.ball in self.canvas.find_overlapping(*self.canvas.coords(b)):
                self.canvas.delete(b)
                self.bricks.remove(b)
                self.ball_speed[1] *= -1
                self.score += 5
                self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")
                break

        if not self.bricks:
            self.canvas.create_text(200, 200, text="WINNER", fill="gold", font="Arial 30")
        elif pos[3] < 400:
            self.root.after(10, self.play)
        else:
            self.canvas.create_text(200, 200, text="GAME OVER", fill="white", font="Arial 30")

if __name__ == "__main__":
    root = tk.Tk()
    game = Arkanoid(root)
    root.mainloop()