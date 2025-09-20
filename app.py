import tkinter as tk

def adder():
    from add.add_car import add_start
    add_start()

def finder():
    from find.find_plate import find_start
    find_start()

window = tk.Tk()
window.title("Parking App")
window.geometry("300x300")

header = tk.Label(window, text="PARKING APP", font=("Arial", 12, "bold"), bg="red", fg="black")
header.pack(side=tk.TOP, fill=tk.X)

add = tk.Button(window, text="ADD A CAR", bg="lightgreen", fg="black", width=30, height=2, command=adder)
add.pack(pady=20)

finde = tk.Button(window, text="FIND A CAR", bg="purple", fg="black", width=30, height=2, command=finder)
finde.pack(pady=20)

window.mainloop()