import tkinter as tk 
def click() :
    print("button clicked")
root = tk.Tk()
root.geometry("300x200")
button = tk.Button(root,text="click me",command=click)
button.pack()
root.mainloop()