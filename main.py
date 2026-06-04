import tkinter as tk

form=tk.Tk()
form.title("Tkinter Test")
tag=tk.Label(text="i am testing tkinter")
tag.pack()
tag2=tk.Label(form, text="Hello World")
tag2.pack()

form.mainloop()