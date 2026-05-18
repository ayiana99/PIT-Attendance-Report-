import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
from datetime import datetime

root = tk.Tk()

root.title("Class Attendance System")
root.geometry("900x550")
root.configure(bg="#FFE5EC")

students = sorted([
    "Abdula, Ayiana",
    "Ayudtod, Cathlene",
    "Bucio, Mary Grace",
    "Sumile, Karl Marty"
], key=str.lower)

header_frame = tk.Frame(root, bg="#FFE5EC")
header_frame.pack(pady=10)

title = tk.Label(
    header_frame,
    text="ATTENDANCE REPORT",
    font=("Britannic Bold", 28, "bold"),
    bg="#FFE5EC",
    fg="#5C5470"
)

title.pack()

subheading1 = tk.Label(
    header_frame,
    text="BSIT-IT1R2",
    font=("Arial", 14, "bold"),
    bg="#FFE5EC",
    fg="#6D6875"
)

subheading1.pack()

subheading2 = tk.Label(
    header_frame,
    text="USTP-CDO",
    font=("Arial", 12),
    bg="#FFE5EC",
    fg="#6D6875"
)

subheading2.pack()

main_frame = tk.Frame(root, bg="#FFFFFF", padx=20, pady=20)
main_frame.pack(pady=10)

student_listbox = tk.Listbox(
    main_frame,
    font=("Arial", 12),
    width=30,
    height=12,
    bg="#FFF1F5",
    fg="#5C5470",
    selectbackground="#FF8FAB",
    relief="flat"
)

student_listbox.grid(row=0, column=0, rowspan=6, padx=20)

for student in students:
    student_listbox.insert(tk.END, student)

style = ttk.Style()

style.theme_use("default")

style.configure(
    "Treeview",
    rowheight=28,
    font=("Arial", 10),
    background="white",
    fieldbackground="white"
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 11, "bold")
)

attendance_table = ttk.Treeview(
    main_frame,
    columns=("Name", "Status", "Time In", "Time Out"),
    show="headings",
    height=12
)

attendance_table.heading("Name", text="Student")
attendance_table.heading("Status", text="Status")
attendance_table.heading("Time In", text="Time In")
attendance_table.heading("Time Out", text="Time Out")

attendance_table.column("Name", width=180)
attendance_table.column("Status", width=120)
attendance_table.column("Time In", width=140)
attendance_table.column("Time Out", width=140)

attendance_table.grid(row=0, column=1, padx=20)

attendance_data = {}

def refresh_table():

    for row in attendance_table.get_children():
        attendance_table.delete(row)

    for student in sorted(attendance_data.keys(), key=str.lower):

        status, time_in, time_out = attendance_data[student]

        attendance_table.insert(
            "",
            tk.END,
            values=(student, status, time_in, time_out)
        )

def mark_present():

    selected_table = attendance_table.selection()

    if selected_table:

        selected_item = attendance_table.item(selected_table[0])

        student = selected_item["values"][0]

    else:

        selected = student_listbox.curselection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Select a student first"
            )
            return

        student = student_listbox.get(selected)

    current_time = datetime.now().strftime("%I:%M:%S %p")

    if student in attendance_data:
        _, _, old_timeout = attendance_data[student]
    else:
        old_timeout = ""

    attendance_data[student] = (
        "Present ✅",
        current_time,
        old_timeout
    )

    refresh_table()

def mark_absent():

    selected_table = attendance_table.selection()

    if selected_table:

        selected_item = attendance_table.item(selected_table[0])

        student = selected_item["values"][0]

    else:

        selected = student_listbox.curselection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Select a student first"
            )
            return

        student = student_listbox.get(selected)

    attendance_data[student] = (
        "Absent ❌",
        "-",
        "-"
    )

    refresh_table()

def time_out():

    selected_table = attendance_table.selection()

    if selected_table:

        selected_item = attendance_table.item(selected_table[0])

        student = selected_item["values"][0]

    else:

        selected = student_listbox.curselection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Select a student first"
            )
            return

        student = student_listbox.get(selected)

    if student not in attendance_data:
        messagebox.showwarning(
            "Warning",
            "Student must be marked Present first"
        )
        return

    status, time_in, _ = attendance_data[student]

    current_time = datetime.now().strftime("%I:%M:%S %p")

    attendance_data[student] = (
        status,
        time_in,
        current_time
    )

    refresh_table()

def add_student():

    new_student = simpledialog.askstring(
        "Add Student",
        "Type student name:"
    )

    if new_student:

        new_student = new_student.strip()

        if new_student in students:
            messagebox.showwarning(
                "Duplicate",
                "Student already exists!"
            )
            return

        students.append(new_student)

        students.sort(key=str.lower)

        student_listbox.delete(0, tk.END)

        for student in students:
            student_listbox.insert(tk.END, student)

        messagebox.showinfo(
            "Added",
            f"{new_student} added successfully!"
        )

def save_attendance():

    if not attendance_data:
        messagebox.showwarning(
            "No Data",
            "No attendance data to save."
        )
        return

    today = datetime.now().strftime("%Y-%m-%d")

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        initialfile=f"Attendance_{today}.txt",
        filetypes=[("Text Files", "*.txt")],
        title="Save Attendance File"
    )

    if not file_path:
        return

    try:
        with open(file_path, "w", encoding="utf-8") as file:

            file.write("ATTENDANCE REPORT\n")
            file.write("BSIT-IT1R2 - USTP CDO\n")
            file.write("=" * 50 + "\n\n")

            for student in sorted(attendance_data.keys(), key=str.lower):

                status, time_in, time_out = attendance_data[student]

                file.write(f"Student : {student}\n")
                file.write(f"Status  : {status}\n")
                file.write(f"Time In : {time_in}\n")
                file.write(f"Time Out: {time_out}\n")
                file.write("-" * 50 + "\n")

        messagebox.showinfo(
            "Saved",
            "Attendance saved successfully!"
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            f"Failed to save file:\n{e}"
        )

def save_and_exit():

    save_attendance()

    root.destroy()

present_button = tk.Button(
    main_frame,
    text="✅ Present",
    font=("Arial", 12, "bold"),
    bg="#95D5B2",
    fg="black",
    width=16,
    relief="flat",
    command=mark_present
)

present_button.grid(row=1, column=1, pady=8)

absent_button = tk.Button(
    main_frame,
    text="❌ Absent",
    font=("Arial", 12, "bold"),
    bg="#F28482",
    fg="black",
    width=16,
    relief="flat",
    command=mark_absent
)

absent_button.grid(row=2, column=1, pady=8)

timeout_button = tk.Button(
    main_frame,
    text="⏰ Time Out",
    font=("Arial", 12, "bold"),
    bg="#84A59D",
    fg="black",
    width=16,
    relief="flat",
    command=time_out
)

timeout_button.grid(row=3, column=1, pady=8)

add_button = tk.Button(
    main_frame,
    text="➕ Add Name",
    font=("Arial", 12, "bold"),
    bg="#A2D2FF",
    fg="black",
    width=16,
    relief="flat",
    command=add_student
)

add_button.grid(row=4, column=1, pady=8)

bottom_frame = tk.Frame(root, bg="#FFE5EC")
bottom_frame.pack(pady=15)

save_button = tk.Button(
    bottom_frame,
    text="💾 Save",
    font=("Arial", 12, "bold"),
    bg="#FF8FAB",
    fg="black",
    padx=20,
    pady=10,
    relief="flat",
    command=save_attendance
)

save_button.grid(row=0, column=0, padx=10)

exit_button = tk.Button(
    bottom_frame,
    text="🚪 Save and Exit",
    font=("Arial", 12, "bold"),
    bg="#6D6875",
    fg="black",
    padx=20,
    pady=10,
    relief="flat",
    command=save_and_exit
)

exit_button.grid(row=0, column=1, padx=10)

root.mainloop()