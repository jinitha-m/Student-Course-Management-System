from tkinter import *
from tkinter import messagebox
import login

class RegisterWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Register")
        self.root.geometry("500x400")
        self.root.config(bg="white")

        Label(self.root, text="Register", font=("Arial", 20, "bold"), bg="white", fg="blue").pack(pady=20)

        Label(self.root, text="Username", font=("Arial", 14), bg="white").pack(pady=5)
        self.username_entry = Entry(self.root, font=("Arial", 14))
        self.username_entry.pack(pady=5)

        Label(self.root, text="Password", font=("Arial", 14), bg="white").pack(pady=5)
        self.password_entry = Entry(self.root, font=("Arial", 14), show="*")
        self.password_entry.pack(pady=5)

        Button(self.root, text="Register", font=("Arial", 14), bg="green", fg="white", command=self.register_user).pack(pady=10)
        Button(self.root, text="Back to Login", font=("Arial", 14), bg="gray", fg="white", command=self.back_to_login).pack()

    def register_user(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error", "All fields are required")
            return

        with open("users.txt", "a") as file:
            file.write(f"{username},{password}\n")

        messagebox.showinfo("Success", "Registration successful")
        self.back_to_login()

    def back_to_login(self):
        self.root.destroy()
        login_root = Tk()
        login.LoginSystem(login_root)
        login_root.mainloop()
