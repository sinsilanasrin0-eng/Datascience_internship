import tkinter as tk
#create the main window
root=tk.Tk()
root.title("My App")
root.geometry("300x200")

#add a label
label=tk.Label(root,text="Hello,Tkinter!")
label.pack(pady=20)

#add a button that closes the app
button=tk.Button(root,text="Exit", command=root.destroy)
button.pack()

#start the application
root.mainloop()

