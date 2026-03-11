from tkinter import *
from PIL import Image, ImageTk
from course import CourseClass
from student import StudentClass
from result import ResultClass
from viewstudentresults import ViewStudentClass  # ✅ Import added

class RMS:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")

        # Load the logo image
        # Load and resize the logo image for the title bar
        logo_img = Image.open("images/logo.png")
        logo_img = logo_img.resize((40, 40), Image.Resampling.LANCZOS)  # Resize to fit nicely in title bar
        self.logo_dash = ImageTk.PhotoImage(logo_img)


        # Title with logo
        title = Label(self.root, text="Student Result Management System", compound="left",
                      image=self.logo_dash, font=("Goudy Old Style", 20, "bold"),
                      bg="#030005", fg="white")
        title.place(x=0, y=0, relwidth=1, height=50)

        # Menu Frame
        M_Frame = LabelFrame(self.root, text="Menus", font=("times new roman", 15), bg="white")
        M_Frame.place(x=10, y=70, width=1340, height=80)

        # Menu Buttons
        Button(M_Frame, text="Course", font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white", cursor="hand2", command=self.add_course).place(x=20, y=5, width=200, height=40)
        
        Button(M_Frame, text="Student", font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white", cursor="hand2", command=self.open_student).place(x=240, y=5, width=200, height=40)

        Button(M_Frame, text="Result", font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white", cursor="hand2", command=self.open_result).place(x=460, y=5, width=200, height=40)

        Button(M_Frame, text="View Student Results", font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white", cursor="hand2", command=self.view_student_result).place(x=680, y=5, width=200, height=40)

        Button(M_Frame, text="Logout", font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white", cursor="hand2", command=self.logout).place(x=900, y=5, width=200, height=40)

        Button(M_Frame, text="Exit", font=("goudy old style", 15, "bold"),
               bg="#0b5377", fg="white", cursor="hand2", command=self.root.destroy).place(x=1120, y=5, width=200, height=40)

        # Background Image
        self.bg_img = Image.open("images/logo_p.png")
        self.bg_img = self.bg_img.resize((920, 350), Image.Resampling.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)
        Label(self.root, image=self.bg_img).place(x=400, y=180, width=920, height=350)

        # Dashboard boxes
        self.lbl_course = Label(self.root, text="Total Courses\n[0]", font=("goudy old style", 20), bd=10,
                                relief=RIDGE, bg="#e43b06", fg="white")
        self.lbl_course.place(x=400, y=530, width=300, height=100)

        self.lbl_student = Label(self.root, text="Total Students\n[0]", font=("goudy old style", 20), bd=10,
                                 relief=RIDGE, bg="blue", fg="white")
        self.lbl_student.place(x=710, y=530, width=300, height=100)

        self.lbl_result = Label(self.root, text="Total result\n[0]", font=("goudy old style", 20), bd=10,
                                relief=RIDGE, bg="green", fg="white")
        self.lbl_result.place(x=1020, y=530, width=300, height=100)

        # Footer
        Footer = Label(self.root, text="SRMS - Student Result Management System\nContact us for any Technical issues: 8217365187",
                       font=("Goudy Old Style", 15), bg="#030005", fg="white", pady=10)
        Footer.pack(side=BOTTOM, fill=X)

    def add_course(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = CourseClass(self.new_win)

    def open_student(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = StudentClass(self.new_win)

    def open_result(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = ResultClass(self.new_win)

    def view_student_result(self):  # ✅ Connected this method to button
        self.new_win = Toplevel(self.root)
        self.new_obj = ViewStudentClass(self.new_win)

    def logout(self):
        self.root.destroy()
        import login
        login_root = Tk()
        login.LoginSystem(login_root)
        login_root.mainloop()

if __name__ == "__main__":
    root = Tk()
    obj = RMS(root)
    root.mainloop()
