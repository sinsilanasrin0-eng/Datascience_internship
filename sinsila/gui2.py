import tkinter as tk

# function to collect and print data
def submit_data():
    name = entry_name.get()
    email = entry_email.get()
    mobile = entry_mobile.get()
    
    print("Name:", name)
    print("Email:", email)
    print("Mobile:", mobile)
    print("-------------------")

# create main window
root = tk.Tk()
root.title("My App")
root.geometry("300x250")

# Labels and Entry fields
tk.Label(root, text="Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Email").pack()
entry_email = tk.Entry(root)
entry_email.pack()

tk.Label(root, text="Mobile").pack()
entry_mobile = tk.Entry(root)
entry_mobile.pack()

# Submit button
submit_btn = tk.Button(root, text="Submit", command=submit_data)
submit_btn.pack(pady=10)

# Exit button
exit_btn = tk.Button(root, text="Exit", command=root.destroy)
exit_btn.pack()

# start application
root.mainloop()