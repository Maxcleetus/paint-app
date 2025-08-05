# This code creates a simple drawing application using Tkinter in Python.
import tkinter as tink
root = tink.Tk()
root.geometry("1100x600")

frame1 = tink.Frame(root, bg="blue", width=1100, height=100)
frame1.grid(row=0, column=0)


frame2 = tink.Frame(root, bg="yellow", width=1100, height=600)
frame2.grid(row=1, column=0)

canvas = tink.Canvas(frame2, bg="white", width=1100, height=600)
canvas.grid(row=0, column=0)

prevPoint = [0,0]
currentPoint = [0,0]

def paint(event):
    global prevPoint,currentPoint
    x = event.x
    y = event.y
    currentPoint = [x,y]
    if prevPoint != [0,0]:
        canvas.create_line(prevPoint[0],prevPoint[1],currentPoint[0],currentPoint[1], fill="black")
    prevPoint = currentPoint
    if event.type == '5':
        prevPoint = [0,0]

canvas.bind("<B1-Motion>", paint)
canvas.bind("<ButtonRelease-1>",paint)
root.resizable(False, False)
root.mainloop()
