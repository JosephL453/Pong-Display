from tkinter import *
import random
from tkinter import messagebox
from time import sleep

window = Tk()
window.title("Ping Pong")
window.geometry("800x600")

canvasWidth = 600
canvasHeight = 500

canvas = Canvas(window, width = canvasWidth, height = canvasHeight, bg = "black")
canvas.pack(expand = YES)

leftPaddleScore = 0
rightPaddleScore = 0

score = canvas.create_text(300,20, font = ("courier", 20), text = "0:0", fill = "blue")
canvas.create_line(canvasWidth/2,0,canvasWidth/2,canvasHeight, fill = "white")

paddleWidth = 15
paddleHeight = 80

class Paddle():
    def __init__(self, canvas, color, x, y, up_key, down_key):
        self.canvas = canvas
        self.yPos = y
        self.rect = canvas.create_rectangle(x,self.yPos,x+paddleWidth,y+paddleHeight, fill = color)
        self.ySpeed = 0
        self.canvas.bind_all(up_key, self.move_up)
        self.canvas.bind_all(down_key, self.move_down)

    def move_up(self, event):
        self.ySpeed = -12

    def move_down(self, event):
        self.ySpeed = 12

    def draw(self):
        self.canvas.move(self.rect, 0, self.ySpeed)
        pos = self.canvas.coords(self.rect)
        if pos[1] <= 0:
            self.ySpeed = 0
        elif pos[3] >= canvasHeight:
            self.ySpeed = 0

leftPaddle = Paddle(canvas,"orange",10,210,"<KeyPress-w>","<KeyPress-s>")
rightPaddle = Paddle(canvas,"blue",577,210,"<KeyPress-Up>","<KeyPress-Down>")

class Ball():
    def __init__(self, canvas, color):
        self.canvas = canvas
        self.ball = canvas.create_oval(10,10,30,30,fill = color)
        self.canvas.move(self.ball,canvasWidth/2,canvasHeight/2)
        self.x = random.choice([-5,5])
        self.y = random.choice([-5,5])

    def move(self):
        global leftPaddleScore, rightPaddleScore
        self.canvas.move(self.ball,self.x,self.y)
        pos = self.canvas.coords(self.ball)
        if pos[1] <= 0:
            self.y = 5
        elif pos[3] >= canvasHeight:
            self.y = -5
        elif pos[0] <= 0:
            rightPaddleScore += 1
            self.canvas.itemconfig(score, text=f"{leftPaddleScore} : {rightPaddleScore}")
            self.reset()
        elif pos[2] >= canvasWidth:
            leftPaddleScore += 1
            self.canvas.itemconfig(score, text=f"{leftPaddleScore} : {rightPaddleScore}")
            self.reset()
        if self.hitPaddle(pos, leftPaddle) or self.hitPaddle(pos, rightPaddle):
            self.x *= -1

    def hitPaddle(self, pos, paddle):
        paddle_pos = self.canvas.coords(paddle.rect)
        return (pos[2] >= paddle_pos[0] and pos[0] <= paddle_pos[2] and pos[3] >= paddle_pos[1] and pos[1] <= paddle_pos[3])

    def reset(self):
        self.canvas.coords(self.ball, 10,10,30,30)
        self.canvas.move(self.ball, canvasWidth/2, canvasHeight/2)
        # self.canvas.move(leftPaddle, 10, canvasHeight/2 - paddleHeight/2)
        # self.canvas.move(rightPaddle, 577, canvasHeight/2 - paddleHeight/2)
        sleep(2)
        self.x = random.choice([-5,5])
        self.y = random.choice([-5,5])
        leftPaddle.ySpeed = 0
        rightPaddle.ySpeed = 0
        

ball = Ball(canvas, "blue")

def gameLoop():
    l = 0
    leftPaddle.draw()
    rightPaddle.draw()
    ball.move()

    if leftPaddleScore > 10 or rightPaddleScore > 10:
        messagebox.showinfo("Game Over", f"Left Player = {leftPaddleScore}; Right Player = {rightPaddleScore}")
        window.destroy()
        return
    window.after(30, gameLoop)

gameLoop()
window.mainloop()
