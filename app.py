import streamlit as st
import sqlite3
import pandas as pd

# Database connection
conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll_no TEXT UNIQUE NOT NULL,
    course TEXT,
    semester INTEGER,
    marks REAL
)
""")
conn.commit()

# Page configuration
st.set_page_config(
    page_title="Student Academic Records",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Academic Record Management")
st.write("Manage student academic information using CRUD operations.")

# Sidebar navigation
menu = st.sidebar.radio(
    "Select Operation",
    ["Create", "Read", "Update", "Delete"]
)

# CREATE
if menu == "Create":
    st.header("➕ Add Student Record")

    with st.form("create_form"):
        name = st.text_input("Student Name")
        roll_no = st.text_input("Roll Number")
        course = st.selectbox(
            "Course",
            ["CSE", "CSE-AIML", "IT", "ECE", "Mechanical"]
        )
        semester = st.number_input(
            "Semester", min_value=1, max_value=8, step=1
        )
        marks = st.number_input(
            "Marks", min_value=0.0, max_value=100.0
        )

        submit = st.form_submit_button("Add Student")

        if submit:
            if not name.strip() or not roll_no.strip():
                st.error("Name and Roll Number are required.")
            else:
                try:
                    cursor.execute("""
                    INSERT INTO students
                    (name, roll_no, course, semester, marks)
                    VALUES (?, ?, ?, ?, ?)
                    """, (name, roll_no, course, semester, marks))

                    conn.commit()
                    st.success("Student record created successfully!")

                except sqlite3.IntegrityError:
                    st.error("Roll Number already exists!")

# READ
elif menu == "Read":
    st.header("📋 Student Records")

    df = pd.read_sql_query(
        "SELECT * FROM students", conn
    )

    if not df.empty:
        st.dataframe(df, use_container_width=True)
        st.write("Total Students:", len(df))
    else:
        st.info("No student records found.")

# UPDATE
elif menu == "Update":
    st.header("✏️ Update Student Record")

    students = cursor.execute(
        "SELECT * FROM students"
    ).fetchall()

    if students:
        student_options = {
            f"{s[2]} - {s[1]}": s[0] for s in students
        }

        selected = st.selectbox(
            "Select Student", list(student_options.keys())
        )

        student_id = student_options[selected]

        student = cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        with st.form("update_form"):
            name = st.text_input("Student Name", value=student[1])
            roll_no = st.text_input("Roll Number", value=student[2])
            course = st.selectbox(
                "Course",
                ["CSE", "CSE-AIML", "IT", "ECE", "Mechanical"],
                index=["CSE", "CSE-AIML", "IT", "ECE",
                       "Mechanical"].index(student[3])
            )
            semester = st.number_input(
                "Semester", 1, 8, value=student[4]
            )
            marks = st.number_input(
                "Marks", 0.0, 100.0, value=float(student[5])
            )

            update = st.form_submit_button("Update Record")

            if update:
                try:
                    cursor.execute("""
                    UPDATE students
                    SET name=?, roll_no=?, course=?,
                        semester=?, marks=?
                    WHERE id=?
                    """, (
                        name, roll_no, course,
                        semester, marks, student_id
                    ))

                    conn.commit()
                    st.success("Record updated successfully!")

                except sqlite3.IntegrityError:
                    st.error("This Roll Number already exists.")

    else:
        st.info("No records available to update.")

# DELETE
elif menu == "Delete":
    st.header("🗑️ Delete Student Record")

    students = cursor.execute(
        "SELECT * FROM students"
    ).fetchall()

    if students:
        student_options = {
            f"{s[2]} - {s[1]}": s[0] for s in students
        }

        selected = st.selectbox(
            "Select Student", list(student_options.keys())
        )

        student_id = student_options[selected]

        confirm = st.checkbox(
            "I confirm that I want to delete this record."
        )

        if st.button("Delete Student", type="primary"):
            if confirm:
                cursor.execute(
                    "DELETE FROM students WHERE id=?",
                    (student_id,)
                )
                conn.commit()
                st.success("Student record deleted!")
            else:
                st.warning("Please confirm before deleting.")

    else:
        st.info("No records available to delete.")

conn.close()