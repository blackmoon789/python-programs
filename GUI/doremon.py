from tkinter import *

root = Tk()
root.title("Full Body Doraemon")
root.geometry("500x650")

canvas = Canvas(root, width=500, height=650, bg="white")
canvas.pack()

# ===== HEAD =====
canvas.create_oval(100, 50, 400, 350, fill="#00AEEF", outline="black", width=2)  # blue head
canvas.create_oval(130, 120, 370, 350, fill="white", outline="black", width=2)   # face

# Eyes
canvas.create_oval(200, 90, 240, 150, fill="white", outline="black")
canvas.create_oval(260, 90, 300, 150, fill="white", outline="black")

# Pupils
canvas.create_oval(215, 110, 225, 130, fill="black")
canvas.create_oval(275, 110, 285, 130, fill="black")

# Nose
canvas.create_oval(240, 150, 270, 180, fill="red", outline="black")

# Nose line
canvas.create_line(255, 180, 255, 250, width=2)

# Mouth
canvas.create_arc(180, 200, 330, 330, start=0, extent=-180, style=ARC, width=2)

# Whiskers
canvas.create_line(150, 220, 230, 220, width=2)
canvas.create_line(150, 250, 230, 240, width=2)
canvas.create_line(150, 190, 230, 200, width=2)

canvas.create_line(280, 220, 360, 220, width=2)
canvas.create_line(280, 240, 360, 250, width=2)
canvas.create_line(280, 200, 360, 190, width=2)

# ===== BODY =====
canvas.create_oval(150, 320, 350, 550, fill="#00AEEF", outline="black", width=2)  # body

# Belly
canvas.create_oval(180, 350, 320, 520, fill="white", outline="black", width=2)

# Pocket
canvas.create_arc(200, 380, 300, 480, start=0, extent=-180, style=ARC, width=2)

# ===== COLLAR & BELL =====
canvas.create_rectangle(180, 330, 320, 360, fill="red", outline="black")
canvas.create_oval(230, 360, 270, 400, fill="yellow", outline="black")
canvas.create_line(250, 360, 250, 400, width=2)

# ===== HANDS =====
# Left hand
canvas.create_oval(120, 360, 180, 420, fill="#00AEEF", outline="black")
canvas.create_oval(100, 400, 160, 460, fill="white", outline="black")

# Right hand
canvas.create_oval(320, 360, 380, 420, fill="#00AEEF", outline="black")
canvas.create_oval(340, 400, 400, 460, fill="white", outline="black")

# ===== LEGS =====
# Left leg
canvas.create_oval(180, 520, 250, 600, fill="white", outline="black")

# Right leg
canvas.create_oval(250, 520, 320, 600, fill="white", outline="black")

root.mainloop()