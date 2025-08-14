import tkinter as tk
import os
import json
from PIL import Image, ImageTk

# Data storage
def load_data(file):
    if not os.path.exists(file):
        with open(file, "w") as f:
            json.dump([], f)
    with open(file, "r") as f:
        return json.load(f)

def save_data(file, data):
    with open(file, "w") as f:
        json.dump(data, f)

# Save contact
def save_val(ename, enumber, window):
    if ename.strip() and enumber.strip():
        data = load_data("store.json")
        data.append({"Name": ename, "Number": enumber})
        save_data("store.json", data)
    window.destroy()
    mainMenuOfContact()

# Create contact window
def createContact(mainMenu):
    mainMenu.destroy()
    addno = tk.Tk()
    addno.title("Add Number")

    tk.Label(addno, text="Enter Name:", padx=40, pady=20).grid(row=0)
    ename = tk.Entry(addno, width=35, border=5)
    ename.grid(row=1)

    tk.Label(addno, text="Enter Number:", padx=40, pady=20).grid(row=2)
    enumber = tk.Entry(addno, width=35, border=5)
    enumber.grid(row=3)

    tk.Button(addno, text="Save Contact", padx=10, pady=10,
              command=lambda: save_val(ename.get(), enumber.get(), addno)).grid(row=4)

# Show contact details
def detail(mainMenu, cName, cNumber):
    mainMenu.destroy()
    detailWindow = tk.Tk()
    detailWindow.title("Details")

    tk.Label(detailWindow, text=cName, width=50).grid(row=0, column=0)
    tk.Label(detailWindow, text=cNumber, width=50).grid(row=1, column=0)

    tk.Button(detailWindow, text="Back",
              command=lambda: [detailWindow.destroy(), mainMenuOfContact()]).grid(row=2, column=0)

# Main menu
def mainMenuOfContact():
    mainMenu = tk.Tk()
    mainMenu.title("Contact Log")

    img = Image.open(r"E:\python\contact\10066795.webp")
    icon = ImageTk.PhotoImage(img)
    mainMenu.iconphoto(False, icon)

    data = load_data("store.json")

    tk.Button(mainMenu, text="Add New Number", padx=20, pady=10,
              command=lambda: createContact(mainMenu)).grid(row=0, column=0, pady=5)

    for i, account in enumerate(data, start=1):
        tk.Button(mainMenu, text=account["Name"], width=50,
                  command=lambda acc=account: detail(mainMenu, acc["Name"], acc["Number"])
                  ).grid(row=i, column=0, pady=2)

    mainMenu.mainloop()

mainMenuOfContact()
