from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

class ViewStudentClass:
    def __init__(self, root):
        self.root = root
        self.root.title("View Student Results")
        self.root.geometry("950x550+100+100")
        self.root.config(bg="white")

        title = Label(self.root, text="View Student Results", font=("goudy old style", 20, "bold"), bg="#262626", fg="white")
        title.pack(side=TOP, fill=X)

        # === Treeview for showing results ===
        self.tree = ttk.Treeview(self.root, columns=("roll", "name", "course", "marks", "full_marks", "percentage"), show='headings')
        
        self.tree.heading("roll", text="Roll No")
        self.tree.heading("name", text="Name")
        self.tree.heading("course", text="Course")
        self.tree.heading("marks", text="Marks Obtained")
        self.tree.heading("full_marks", text="Full Marks")
        self.tree.heading("percentage", text="Percentage")

        self.tree.column("roll", width=100)
        self.tree.column("name", width=150)
        self.tree.column("course", width=150)
        self.tree.column("marks", width=120)
        self.tree.column("full_marks", width=100)
        self.tree.column("percentage", width=100)

        self.tree.pack(fill=BOTH, expand=1, padx=20, pady=20)

        self.tree.bind("<ButtonRelease-1>", self.get_selected_row)

        # === Buttons ===
        frame_btns = Frame(self.root, bg="white")
        frame_btns.pack(fill=X, padx=20)

        btn_delete = Button(frame_btns, text="Delete", font=("goudy old style", 15), bg="#f44336", fg="white", command=self.delete_record)
        btn_delete.pack(side=LEFT, padx=10, pady=10)

        # === Variables to hold selected row ===
        self.selected_roll = None

        # Load data initially
        self.show_data()

    def get_selected_row(self, event):
        """Triggered when a row is selected in the Treeview."""
        selected = self.tree.focus()
        values = self.tree.item(selected, 'values')
        if values:
            self.selected_roll = values[0]  # Store roll number of selected row

    def delete_record(self):
        """Delete selected student record from database."""
        if not self.selected_roll:
            messagebox.showwarning("Select Student", "Please select a student to delete.")
            return
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete student with Roll No {self.selected_roll}?")
        if confirm:
            try:
                con = sqlite3.connect("rms.db")
                cur = con.cursor()
                cur.execute("DELETE FROM result WHERE roll = ?", (self.selected_roll,))
                con.commit()
                con.close()
                messagebox.showinfo("Deleted", f"Record with Roll No {self.selected_roll} has been deleted.")
                self.selected_roll = None  # Clear selection
                self.show_data()
            except Exception as ex:
                messagebox.showerror("Database Error", f"Error deleting record: {str(ex)}")

    def show_data(self):
        """Fetch data from database and populate the Treeview."""
        try:
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            cur.execute("SELECT roll, name, course, marks_obtained, full_marks FROM result")
            rows = cur.fetchall()

            self.tree.delete(*self.tree.get_children())

            for row in rows:
                roll, name, course, marks_obtained, full_marks = row
                try:
                    percentage = (float(marks_obtained) / float(full_marks)) * 100
                    percentage = f"{percentage:.2f}%"
                except:
                    percentage = "N/A"
                self.tree.insert('', END, values=(roll, name, course, marks_obtained, full_marks, percentage))

            con.close()
        except Exception as ex:
            messagebox.showerror("Database Error", f"Error due to: {str(ex)}")

if __name__ == "__main__":
    root = Tk()
    obj = ViewStudentClass(root)
    root.mainloop()
