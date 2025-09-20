import tkinter as tk
from tkinter import ttk
import re
from database.database import mycursur, conn

# Create the main window
root = tk.Tk()
root.title("Add Car")
root.geometry("500x400")

header = tk.Label(root, text="ADD A NEW CAR TO PARKING", font=("Arial", 12, "bold"), bg="green", fg="black")
header.pack(side=tk.TOP, fill=tk.X)

# car name and model frame
car_info = tk.Frame(
    root,
    padx=10,
    pady=10,
    height=5,
)
car_info.pack(padx=10, pady=10)

# Name input - FIXED VERSION
name_header = tk.Label(car_info, text="Name: ", font=("Arial", 12))
name_header.grid(row=0, column=0)

# Create Entry widget first, then grid it
car_name_entry = tk.Entry(car_info, font=("Arial", 12), justify="center", width=20)
car_name_entry.grid(row=0, column=1)

# Model input - FIXED VERSION  
model_header = tk.Label(car_info, text="Model: ", font=("Arial", 12))
model_header.grid(row=1, column=0)

model_entry = tk.Entry(car_info, font=("Arial", 12), justify="center", width=20)
model_entry.grid(row=1, column=1)

# plate number frame
plate_frame = tk.Frame(
    root,
    padx=10,
    pady=10,
    height=70
)
plate_frame.pack(padx=10, pady=10, fill=tk.BOTH)

plate_number_label = tk.Label(plate_frame, text="plate number: ", font=("Arial", 11))
plate_number_label.grid(row=0, column=0)

# Plate number entries - FIXED VERSION
plate_num = tk.Entry(plate_frame, font=("Arial", 12, "bold"), justify="center")
plate_num.grid(row=0, column=1)

# car color frame
color_frame = tk.Frame(root, padx=10, pady=10, height=20)
color_frame.pack(padx=10, pady=10, fill=tk.BOTH)

color_header = tk.Label(color_frame, text="car color: ", font=("Arial", 11))
color_header.grid(row=0, column=0)

car_color_combo = ttk.Combobox(color_frame, values=["red", "black", "white", "blue"], state='readonly', font=("Arial", 12), justify="center")
car_color_combo.grid(row=0, column=1)

# FUNCTION TO PRINT CAR NAME
def name_validation():
    name = car_name_entry.get().strip()
    name_pattern = r"[a-z]"
    if re.match(name_pattern, name):
        print(f"car name: {name}")
        return name
    else:
        print("incorrect entry")
        return None
    
def model_validation():
    model = model_entry.get().strip()
    model_pattern = r"[a-z]"
    if re.match(model_pattern, model):
        print(f"model name: {model}")
        return model
    else:
        print("incorrect entry")
        return None
    
def plate_validation():
    plate = plate_num.get().strip()
    plate_pattern = r"^\d{2}[a-zA-Z]{1}\d{3}-iran\d{2}$"
    if re.match(plate_pattern, plate):
        print(f"plate: {plate}")
        return plate
    else:
        print("incorrect entry")
        return None

def color_validation():
    selected_color = car_color_combo.get()
    if selected_color:
        print(f"selected color: {selected_color}")
        return True
    else:
        print("No color selected!")
        return False


def validations():
    model_validation()
    name_validation()
    plate_validation()
    color_validation()


# Update the ADD button to use our function
check_button = tk.Button(
    root, 
    width=60, 
    bg="lightcoral", 
    fg="white", 
    text="CHECK CAR DATA", 
    command=validations,
)
check_button.pack(pady=20)

def add_to_database():
    car_name = car_name_entry.get().strip()
    car_model = model_entry.get().strip()
    car_plate = plate_num.get()
    car_color = car_color_combo.get().strip()

    query = "INSERT INTO parking (name, model, plate, color) VALUES (?, ?, ?, ?)"
    mycursur.execute(query, (car_name, car_model, car_plate, car_color))
    conn.commit()

add_button = tk.Button(
    root, 
    width=60, 
    bg="green", 
    fg="white", 
    text="ADD CAR", 
    command=add_to_database,
)
add_button.pack(pady=20)


def add_start():
    root.mainloop()

