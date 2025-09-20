from database.database import mycursur, conn
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Find Car By Plate Number")
root.geometry("400x500")

header = tk.Label(root, text="Find Car", bg="purple", fg="white", font=("Arial", 12, "bold"))
header.pack(side=tk.TOP, fill=tk.X)

title = tk.Label(root, text="find by plate: ", font=("Arial", 12))
title.pack(pady=20)

plate = tk.Entry(root, width=20, justify="center", font=("Arial", 12))
plate.pack(pady=10)

# Result display area
result_frame = tk.Frame(root, padx=20, pady=10)
result_frame.pack(fill=tk.BOTH, expand=True)

result_text = tk.Text(result_frame, height=15, width=50, font=("Arial", 10))
result_text.pack(fill=tk.BOTH, expand=True)

def find_car():
    """FIXED VERSION: Find car with proper error handling"""
    
    # Step 1: Get and validate input
    car_plate = plate.get().strip()
    
    if not car_plate:
        messagebox.showwarning("Input Error", "Please enter a plate number!")
        return
    
    # Step 2: Clear previous results
    result_text.delete(1.0, tk.END)
    result_text.insert(tk.END, f"Searching for plate: {car_plate}\n")
    result_text.insert(tk.END, "-" * 40 + "\n\n")
    
    try:
        # Step 3: CORRECT SQL Query with placeholders
        # ✅ Using ? placeholder instead of f-string
        query = "SELECT * FROM parking WHERE plate = ?"
        
        # Step 4: Execute query safely
        mycursur.execute(query, (car_plate,))
        
        # Step 5: Fetch the result
        result = mycursur.fetchone()
        
        # Step 6: Process and display result
        if result:
            # Assuming your table structure: (id, name, model, plate, color)
            # Adjust column indices based on your actual table structure
            result_text.insert(tk.END, "🚗 CAR FOUND!\n\n")
            
            # If your table has these columns in order:
            if len(result) >= 4:
                result_text.insert(tk.END, f"Name: {result[0]}\n")
                result_text.insert(tk.END, f"Model: {result[1]}\n") 
                result_text.insert(tk.END, f"Plate: {result[2]}\n")
                result_text.insert(tk.END, f"Color: {result[3]}\n")
            else:
                # Fallback: show all data
                result_text.insert(tk.END, f"Full Data: {result}\n")
            
            print(f"✅ Car found: {result}")
            
        else:
            result_text.insert(tk.END, f"❌ No car found with plate: {car_plate}\n")
            result_text.insert(tk.END, "\nTips:\n")
            result_text.insert(tk.END, "- Check the plate number format\n")
            result_text.insert(tk.END, "- Make sure the car is in the database\n")
            print(f"❌ No car found with plate: {car_plate}")
            
    except Exception as e:
        # Step 7: Handle any database errors
        error_msg = f"Database Error: {str(e)}"
        result_text.insert(tk.END, f"❌ {error_msg}\n")
        print(f"❌ Database error: {e}")
        messagebox.showerror("Database Error", error_msg)

def clear_search():
    """Clear search input and results"""
    plate.delete(0, tk.END)
    result_text.delete(1.0, tk.END)

# Buttons frame
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

find_btn = tk.Button(button_frame, width=12, text="Find", font=("Arial", 12), 
                    bg="purple", fg="white", command=find_car)
find_btn.pack(side=tk.LEFT, padx=5)

clear_btn = tk.Button(button_frame, width=12, text="Clear", font=("Arial", 12), 
                     bg="orange", fg="white", command=clear_search)
clear_btn.pack(side=tk.LEFT, padx=5)

def find_start():
    root.mainloop()

