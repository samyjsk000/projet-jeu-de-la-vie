## BOURICHA Samy
import random
import os
import tkinter as tk
from tkinter import messagebox

class LifeSim:
    def __init__(self, h:int, w:int, seed:int):
        self.h = h
        self.w = w
        self.seed = seed
        self.board = [["-" for _ in range(w)] for _ in range(h)]

    def setWidth(self, val:int):
        self.w = val
        self.board = [["-" for _ in range(val)] for _ in range(self.h)]

    def setHeight(self, val:int):
        self.h = val
        self.board = [["-" for _ in range(self.w)] for _ in range(val)]

    def setSeed(self, val:int):
        self.seed = val

    def getWidth(self):
        return self.w

    def getHeight(self):
        return self.h

    def getSeed(self):
        return self.seed

    def setSpot(self, r:int, c:int, state:bool):
        if self.inBounds(r, c):
            self.board[r][c] = "*" if state else "-"

    def showBoard(self):
        for r in self.board:
            print(" ".join(r))

    def inBounds(self, r:int, c:int)->bool:
        return 0 <= r < self.h and 0 <= c < self.w

    def neighbors(self, r:int, c:int) -> int:
        around = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
        cnt = 0
        for dr,dc in around:
            rr,cc = r+dr, c+dc
            if self.inBounds(rr,cc) and self.board[rr][cc] == "*":
                cnt += 1
        return cnt

    def randomize(self):
        filled = 0
        while filled < self.seed:
            rr = random.randint(0, self.h-1)
            cc = random.randint(0, self.w-1)
            if self.board[rr][cc] != "*":
                self.setSpot(rr, cc, True)
                filled += 1

    def empty(self)->bool:
        for r in self.board:
            if "*" in r:
                return False
        return True

    def evolve(self):
        nxt = [["-" for _ in range(self.w)] for _ in range(self.h)]
        for r in range(self.h):
            for c in range(self.w):
                nb = self.neighbors(r,c)
                if self.board[r][c] == "*":
                    nxt[r][c] = "*" if 2 <= nb <= 3 else "-"
                else:
                    if nb == 3:
                        nxt[r][c] = "*"
        self.board = nxt

    def loop(self):
        self.randomize()
        self.showBoard()
        step = input("Press y for next: ")
        while step == "y" and not self.empty():
            os.system("clear")
            self.evolve()
            self.showBoard()
            step = input("Press y for next: ")


class LifeUI:
    CELL = 20
    DELAY = 150

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Life Simulation")

        top = tk.Frame(self.root)
        top.pack(side="top")

        tk.Label(top, text="Height:").grid(row=0, column=0)
        tk.Label(top, text="Width:").grid(row=0, column=2)

        self.h_input = tk.Entry(top, width=5)
        self.w_input = tk.Entry(top, width=5)
        self.h_input.grid(row=0, column=1)
        self.w_input.grid(row=0, column=3)

        self.h_input.insert(0, "20")
        self.w_input.insert(0, "20")

        tk.Button(top, text="Build", command=self.makeGrid).grid(row=0, column=4, padx=10)

        self.go_btn = tk.Button(top, text="Run", command=self.go)
        self.halt_btn = tk.Button(top, text="Pause", command=self.halt)
        self.clean_btn = tk.Button(top, text="Reset", command=self.clean)

        self.go_btn.grid(row=1, column=0, pady=5)
        self.halt_btn.grid(row=1, column=1)
        self.clean_btn.grid(row=1, column=2)

        self.canvas = tk.Canvas(self.root, bg="white")
        self.canvas.pack()

        self.sim = None
        self.active = False

        self.canvas.bind("<Button-1>", self.flipCell)

        self.root.mainloop()

    def makeGrid(self):
        h = int(self.h_input.get())
        w = int(self.w_input.get())
        self.sim = LifeSim(h, w, 0)
        self.canvas.config(width=w*self.CELL, height=h*self.CELL)
        self.paint()

    def paint(self):
        self.canvas.delete("all")
        for r in range(self.sim.h):
            for c in range(self.sim.w):
                x1, y1 = c*self.CELL, r*self.CELL
                x2, y2 = x1+self.CELL, y1+self.CELL
                color = "black" if self.sim.board[r][c] == "*" else "white"
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")

    def flipCell(self, e):
        if self.sim is None:
            return
        c = e.x // self.CELL
        r = e.y // self.CELL
        self.sim.board[r][c] = "-" if self.sim.board[r][c] == "*" else "*"
        self.paint()

    def go(self):
        if self.sim is None:
            return
        self.active = True
        self.step()

    def halt(self):
        self.active = False

    def clean(self):
        if self.sim is None:
            return
        for r in range(self.sim.h):
            for c in range(self.sim.w):
                self.sim.board[r][c] = "-"
        self.paint()

    def step(self):
        if not self.active:
            return
        before = [row[:] for row in self.sim.board]
        self.sim.evolve()
        self.paint()

        if before == self.sim.board:
            self.active = False
            messagebox.showinfo("Still", "Pattern is stable.")
            return
        if self.sim.empty():
            self.active = False
            messagebox.showinfo("Done", "All cells cleared.")
            return

        self.root.after(self.DELAY, self.step)

LifeUI()
