import streamlit as st
import random
import pandas as pd

st.title("Exam Seating Arrangement System")



branches = st.text_input("Enter Branches (comma-separated)", "CSE, ECE, ME")
roll_ranges = st.text_input("Enter Roll Ranges (comma-separated)", "1-30,1-25,1-40")
num_rooms = st.number_input("Number of Classrooms", min_value=1, value=2)
rows = st.number_input("Rows per classroom", min_value=1, value=3)
cols = st.number_input("Columns per classroom", min_value=1, value=5)

if st.button("Generate Seating"):
    branch_list = branches.split(',')
    roll_list = roll_ranges.split(',')

    
    students = []
    for b, r in zip(branch_list, roll_list):
        start, end = map(int, r.split('-'))
        for i in range(start, end + 1):
            students.append(f"{b.strip()}{str(i).zfill(3)}")

    total_seats_per_room = rows * cols
    total_capacity = total_seats_per_room * num_rooms

    if len(students) > total_capacity:
        st.error("⚠ Not enough seats across classrooms!")
    else:
        random.shuffle(students)
        st.success("Seating Generated Successfully")
        
        
        rooms = [students[i:i+total_seats_per_room] for i in range(0, len(students), total_seats_per_room)]
        while len(rooms) < num_rooms:
            rooms.append([])

        for room_no, room_students in enumerate(rooms, start=1):
            st.subheader(f" Classroom {room_no}")
            seats = [[None for _ in range(cols)] for _ in range(rows)]
            idx = 0

            for r in range(rows):
                for c in range(cols):
                    if idx < len(room_students):
                        for attempt in range(len(room_students)):
                            student = room_students[idx]
                            branch = ''.join(filter(str.isalpha, student))

                            conflict = False
                            if r > 0 and seats[r - 1][c]:
                                if branch == ''.join(filter(str.isalpha, seats[r - 1][c])):
                                    conflict = True
                            if c > 0 and seats[r][c - 1]:
                                if branch == ''.join(filter(str.isalpha, seats[r][c - 1])):
                                    conflict = True

                            if not conflict:
                                seats[r][c] = student
                                idx += 1
                                break
                            else:
                                room_students.append(room_students.pop(idx))

            df = pd.DataFrame(seats)
            st.table(df)  

        
            csv = df.to_csv(index=False)
            st.download_button(f"📥 Download Classroom {room_no} Seating", csv, f"classroom_{room_no}.csv")
