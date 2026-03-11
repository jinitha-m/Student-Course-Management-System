import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from PIL import Image, ImageTk


class ResultClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")
        self.root.focus_force()

        # ==== Variables ====
        self.var_roll = tk.StringVar()
        self.var_name = tk.StringVar()
        self.var_course = tk.StringVar()
        self.var_marks_obtained = tk.StringVar()
        self.var_full_marks = tk.StringVar()

        # === Title ===
        title = tk.Label(self.root, text="Add Student Result", font=("goudy old style", 20, "bold"), bg="#0f4d7d", fg="white")
        title.place(x=10, y=15, width=1330)


        

        # === Content ===
        lbl_select_student = tk.Label(self.root, text="Select Student", font=("goudy old style", 15), bg="white").place(x=20, y=100)
        self.cmb_student = ttk.Combobox(self.root, textvariable=self.var_roll, values=self.fetch_student_rolls(), state="readonly", justify=tk.LEFT, font=("goudy old style", 15))
        self.cmb_student.place(x=180, y=100, width=300)
        self.cmb_student.set("Select")
        btn_search = tk.Button(self.root, text="Search", font=("goudy old style", 15), bg="#4caf50", fg="white", cursor="hand2", command=self.load_student_details)
        btn_search.place(x=500, y=100, width=100, height=30)

        lbl_name = tk.Label(self.root, text="Name", font=("goudy old style", 15), bg="white").place(x=20, y=140)
        self.txt_name = tk.Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow", state="readonly")
        self.txt_name.place(x=180, y=140, width=300)

        lbl_course = tk.Label(self.root, text="Course", font=("goudy old style", 15), bg="white").place(x=20, y=180)
        self.txt_course = tk.Entry(self.root, textvariable=self.var_course, font=("goudy old style", 15), bg="lightyellow", state="readonly")
        self.txt_course.place(x=180, y=180, width=300)

        lbl_marks_obtained = tk.Label(self.root, text="Marks Obtained", font=("goudy old style", 15), bg="white").place(x=20, y=220)
        self.txt_marks_obtained = tk.Entry(self.root, textvariable=self.var_marks_obtained, font=("goudy old style", 15), bg="lightyellow")
        self.txt_marks_obtained.place(x=180, y=220, width=300)

        lbl_full_marks = tk.Label(self.root, text="Full Marks", font=("goudy old style", 15), bg="white").place(x=20, y=260)
        self.txt_full_marks = tk.Entry(self.root, textvariable=self.var_full_marks, font=("goudy old style", 15), bg="lightyellow")
        self.txt_full_marks.place(x=180, y=260, width=300)

        # Buttons
        btn_submit = tk.Button(self.root, text="Submit", font=("goudy old style", 15), bg="#2196f3", fg="white", cursor="hand2", command=self.add_result)
        btn_submit.place(x=180, y=320, width=150, height=40)
        btn_clear = tk.Button(self.root, text="Clear", font=("goudy old style", 15), bg="#607d8b", fg="white", cursor="hand2", command=self.clear_fields)
        btn_clear.place(x=340, y=320, width=150, height=40)

        self.create_result_table()

        self.bg_img = Image.open("images/result127.png")
        self.bg_img = self.bg_img.resize((920, 350), Image.Resampling.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)
        self.bg_label = tk.Label(self.root, image=self.bg_img)
        self.bg_label.place(x=600, y=100, width=700, height=500)


    def fetch_student_rolls(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        cur.execute("SELECT roll FROM student")
        rolls = cur.fetchall()
        con.close()
        return [r[0] for r in rolls]

    def load_student_details(self):
        roll_no = self.var_roll.get()
        if roll_no == "Select":
            messagebox.showerror("Error", "Please select a student roll number.")
            return
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        cur.execute("SELECT name, course FROM student WHERE roll=?", (roll_no,))
        student_data = cur.fetchone()
        con.close()
        if student_data:
            self.var_name.set(student_data[0])
            self.var_course.set(student_data[1])
        else:
            self.var_name.set("")
            self.var_course.set("")
            messagebox.showerror("Error", "Student not found with the selected Roll No.")

    def create_result_table(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS result(
            roll TEXT PRIMARY KEY,
            name TEXT,
            course TEXT,
            marks_obtained TEXT,
            full_marks TEXT,
            FOREIGN KEY (roll) REFERENCES student(roll) ON DELETE CASCADE
        )''')
        con.commit()
        con.close()

    def add_result(self):
        if self.var_roll.get() == "Select" or self.var_marks_obtained.get() == "" or self.var_full_marks.get() == "":
            messagebox.showerror("Error", "All fields are required.")
            return
        try:
            marks_obtained = int(self.var_marks_obtained.get())
            full_marks = int(self.var_full_marks.get())
            if marks_obtained > full_marks:
                messagebox.showerror("Error", "Marks obtained cannot be greater than full marks.")
                return
        except ValueError:
            messagebox.showerror("Error", "Invalid input for marks.")
            return

        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            cur.execute("INSERT INTO result VALUES (?, ?, ?, ?, ?)", (
                self.var_roll.get(),
                self.var_name.get(),
                self.var_course.get(),
                self.var_marks_obtained.get(),
                self.var_full_marks.get()
            ))
            con.commit()
            messagebox.showinfo("Success", "Result added successfully.")
            self.clear_fields()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Result for this student already exists. You can update it in the 'View Student Results' section.")
        con.close()

    def clear_fields(self):
        self.var_roll.set("Select")
        self.var_name.set("")
        self.var_course.set("")
        self.var_marks_obtained.set("")
        self.var_full_marks.set("")

if __name__ == "__main__":
    root = tk.Tk()
    obj = ResultClass(root)
    root.mainloop()
