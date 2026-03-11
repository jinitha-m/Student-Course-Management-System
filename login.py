from tkinter import *
from tkinter import messagebox
import register
import dashboard

class LoginSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("500x400")
        self.root.config(bg="white")

        title = Label(self.root, text="Login Page", font=("Arial", 20, "bold"), bg="white", fg="blue")
        title.pack(pady=20)

        Label(self.root, text="Username", font=("Arial", 14), bg="white").pack(pady=5)
        self.username_entry = Entry(self.root, font=("Arial", 14))
        self.username_entry.pack(pady=5)

        Label(self.root, text="Password", font=("Arial", 14), bg="white").pack(pady=5)
        self.password_entry = Entry(self.root, font=("Arial", 14), show="*")
        self.password_entry.pack(pady=5)

        Button(self.root, text="Login", font=("Arial", 14), bg="green", fg="white", command=self.login).pack(pady=10)
        Button(self.root, text="Register", font=("Arial", 14), bg="blue", fg="white", command=self.open_register).pack()

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        try:
            with open("users.txt", "r") as file:
                users = file.readlines()

            for user in users:
                uname, pwd = user.strip().split(",")
                if uname == username and pwd == password:
                    messagebox.showinfo("Success", "Login successful")
                    self.root.destroy()
                    dash_root = Tk()
                    dashboard.RMS(dash_root)
                    dash_root.mainloop()
                    return

            messagebox.showerror("Error", "Invalid username or password")

        except FileNotFoundError:
            messagebox.showerror("Error", "User database not found")

    def open_register(self):
        self.root.destroy()
        reg_root = Tk()
        register.RegisterWindow(reg_root)
        reg_root.mainloop()

if __name__ == "__main__":
    root = Tk()
    LoginSystem(root)
    root.mainloop()
