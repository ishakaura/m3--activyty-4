import tkinter as tk

root = tk.Tk()
root.title("My Grid Desktop App")

# Create buttons in grid form
for i in range(3):
    for j in range(3):
        btn = tk.Button(root, text=f"Box {i},{j}", width=10, height=3)
        btn.grid(row=i, column=j)

root.mainloop()