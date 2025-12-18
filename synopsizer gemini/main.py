from tkinter import *
from tkinter import ttk
import requests
from bs4 import BeautifulSoup
import os
import google.generativeai as genai
import certifi
from PIL import Image, ImageTk

############# constants ################
robot_path = "synopsizer gemini/screaming_robot.png"
my_api_key = os.getenv("API_KEY")
genai.configure(api_key=my_api_key)  # or hardcode for testing

headers = {"User-Agent": "Mozilla/5.0"}
count = 1  # start at 1

############### functions ###################

def get_next_summary_filename():
    global count
    while os.path.exists(f"summary {count}.txt"):
        count += 1
    return f"summary {count}.txt"

def show_preview(summary_text, title):
    preview_window = Toplevel(window)
    preview_window.title("Preview Summary")
    preview_window.configure(bg="black")
    preview_window.geometry("600x400")

    label = Label(preview_window, text=f"Preview: {title}", fg="red", bg="black",
                  font=("Courier", 16, "bold"))
    label.pack(pady=10)

    text_widget = Text(preview_window, wrap=WORD, bg="black", fg="red",
                       font=("Courier", 12))
    text_widget.insert(END, summary_text)
    text_widget.config(state=DISABLED)
    text_widget.pack(padx=20, pady=10, fill=BOTH, expand=True)

    scrollbar = Scrollbar(preview_window, command=text_widget.yview)
    text_widget.config(yscrollcommand=scrollbar.set)
    scrollbar.pack(side=RIGHT, fill=Y)

    def save_summary():
        try:
            with open(f"{title} summary", "w") as f:
                f.write(summary_text)
        except OSError:
            filename = get_next_summary_filename()
            with open(filename, "w") as f:
                f.write(summary_text)
        preview_window.destroy()

    save_button = Button(preview_window, text="Save Summary", command=save_summary,
                         bg="black", fg="red", font=("Courier", 12, "bold"))
    save_button.pack(pady=10)

def search():
    url_request = entry.get()
    response = requests.get(url_request, headers=headers, verify=certifi.where())
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')
    body = soup.body
    stripped_bod = body.get_text(strip=True)
    title_tag = soup.find("h1")
    title = title_tag.get_text(strip=True) if title_tag else "Untitled"

    model = genai.GenerativeModel("gemini-2.5-flash")
    responseai = model.generate_content(
        f"give me the main takeaways for this document, synopsize using bullet points, "
        f"including a single paragraph summary: {stripped_bod}"
    )

    show_preview(responseai.text, title)

########### window Setup ##########
window = Tk()
window.title("Synopsizer 3000")
window.configure(bg="black")
window.geometry("800x600")  # Bigger window

frame = Frame(window, bg="black", padx=40, pady=40)
frame.pack(fill=BOTH, expand=True)

########## Red text #########################
title_label = Label(frame, text="Synopsizer 3000", fg="red", bg="black",
                    font=("Courier", 24, "italic"))
title_label.pack(pady=(0, 20))

############### Entry field ############
entry = Entry(frame, width=50, font=("Courier", 14), bg="black", fg="red",
              insertbackground="red")

def on_entry_click(event):
    if entry.get() == "enter your url here":
        entry.delete(0, END)
        entry.config(fg="red")

entry.insert(0, "enter your url here")
entry.bind("<FocusIn>", on_entry_click)
entry.pack(pady=10)

############## image and resize ####################
try:
    original_img = Image.open(robot_path)
    resized_img = original_img.resize((300, 300))  # Width x Height in pixels
    mascot_img = ImageTk.PhotoImage(resized_img)

    mascot_label = Label(frame, image=mascot_img, bg="black")
    mascot_label.image = mascot_img  # Prevent garbage collection
    mascot_label.pack(pady=20)
except Exception as e:
    print("Error loading image:", e)

############## Synopsize button ###########################
synop_button = Button(frame, text="Synopsize", command=search,
                      bg="black", fg="red", font=("Courier", 14, "bold"))
synop_button.pack(pady=10)

window.mainloop()