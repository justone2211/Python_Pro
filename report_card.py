from fpdf import FPDF

# -------- STUDENT INPUT --------
school_name = input("Enter School Name: ")
student_name = input("Enter Student Name: ")
student_class = input("Enter Class: ")
roll_no = input("Enter Roll Number: ")

subjects = ["Math", "Science", "English", "History", "Computer"]
marks = []

for sub in subjects:
    mark = int(input(f"Enter marks for {sub}: "))
    marks.append(mark)

# -------- CALCULATIONS --------
total = sum(marks)
percentage = total / len(subjects)

# Grade logic
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
else:
    grade = "Fail"

# -------- CREATE PDF --------
pdf = FPDF()
pdf.add_page()

# Title
pdf.set_font("Arial", "B", 18)
pdf.cell(0, 10, school_name, ln=True, align="C")

pdf.set_font("Arial", "B", 14)
pdf.cell(0, 10, "Student Report Card", ln=True, align="C")

pdf.ln(10)

# Student details
pdf.set_font("Arial", "", 12)
pdf.cell(0, 8, f"Student Name: {student_name}", ln=True)
pdf.cell(0, 8, f"Class: {student_class}", ln=True)
pdf.cell(0, 8, f"Roll No: {roll_no}", ln=True)

pdf.ln(10)

# -------- MARKS TABLE --------
pdf.set_font("Arial", "B", 12)
pdf.cell(80, 10, "Subject", border=1)
pdf.cell(40, 10, "Marks", border=1, ln=True)

pdf.set_font("Arial", "", 12)

for i in range(len(subjects)):
    pdf.cell(80, 10, subjects[i], border=1)
    pdf.cell(40, 10, str(marks[i]), border=1, ln=True)

pdf.ln(10)

# Result
pdf.set_font("Arial", "B", 12)
pdf.cell(0, 8, f"Total Marks: {total}", ln=True)
pdf.cell(0, 8, f"Percentage: {percentage:.2f}%", ln=True)
pdf.cell(0, 8, f"Grade: {grade}", ln=True)

pdf.ln(20)

# Signature
pdf.cell(0, 8, "Class Teacher Signature", ln=True, align="R")

# Save PDF
pdf.output("report_card.pdf")

print("Report Card Generated Successfully!")