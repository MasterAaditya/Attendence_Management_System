import pandas as pd
import streamlit as st


# ---------------------------------------------------------------
# Employee class (same logic as your original code)
# ---------------------------------------------------------------
class Employee:

    def __init__(self, name, department, working_days, days_present):
        self.name = name
        self.department = department
        self.working_days = working_days
        self.days_present = days_present

    def calculate_percentage(self):
        return (self.days_present / self.working_days) * 100

    def to_dict(self):
        return {
            "Name": self.name,
            "Department": self.department,
            "Working Days": self.working_days,
            "Days Present": self.days_present,
            "Attendance (%)": round(self.calculate_percentage(), 2),
        }


# ---------------------------------------------------------------
# Page setup
# ---------------------------------------------------------------
st.set_page_config(page_title="Employee Attendance", page_icon="🗓️", layout="wide")

st.title("🗓️ Employee Attendance Tracker")
st.caption("Add employees, view attendance percentage and total present days.")

# Keep employees in session state so they survive reruns
if "employees" not in st.session_state:
    st.session_state.employees = [
        Employee("Priya Verma", "Marketing", 25, 20),
        Employee("Amit Patel", "IT", 25, 22),
        Employee("Rahul Sharma", "HR", 25, 18),
    ]

# ---------------------------------------------------------------
# Sidebar: add a new employee
# ---------------------------------------------------------------
with st.sidebar:
    st.header("➕ Add Employee")

    with st.form("add_employee_form", clear_on_submit=True):
        name = st.text_input("Name")
        department = st.selectbox(
            "Department", ["Marketing", "IT", "HR", "Finance", "Sales", "Operations", "Other"]
        )
        working_days = st.number_input("Working Days", min_value=1, max_value=31, value=25, step=1)
        days_present = st.number_input("Days Present", min_value=0, max_value=31, value=0, step=1)
        submitted = st.form_submit_button("Add Employee", use_container_width=True)

    if submitted:
        if not name.strip():
            st.error("Please enter a name.")
        elif days_present > working_days:
            st.error("Days present cannot be more than working days.")
        else:
            st.session_state.employees.append(
                Employee(name.strip(), department, int(working_days), int(days_present))
            )
            st.success(f"Added {name.strip()}")

    if st.button("🗑️ Clear all employees", use_container_width=True):
        st.session_state.employees = []
        st.rerun()

# ---------------------------------------------------------------
# Main area
# ---------------------------------------------------------------
employees = st.session_state.employees

if not employees:
    st.info("No employees yet. Use the sidebar to add one.")
    st.stop()

df = pd.DataFrame([e.to_dict() for e in employees])

# Summary metrics
total_present = sum(e.days_present for e in employees)
avg_attendance = df["Attendance (%)"].mean()
best = df.loc[df["Attendance (%)"].idxmax()]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Employees", len(employees))
c2.metric("Total Present Days", total_present)
c3.metric("Average Attendance", f"{avg_attendance:.1f}%")
c4.metric("Top Attendance", best["Name"], f"{best['Attendance (%)']}%")

st.divider()

tab_table, tab_cards, tab_chart = st.tabs(["📋 Table", "👤 Employee Cards", "📊 Chart"])

with tab_table:
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Attendance (%)": st.column_config.ProgressColumn(
                "Attendance (%)", min_value=0, max_value=100, format="%.2f%%"
            )
        },
    )

with tab_cards:
    cols = st.columns(3)
    for i, emp in enumerate(employees):
        with cols[i % 3]:
            with st.container(border=True):
                st.subheader(emp.name)
                st.write(f"**Department:** {emp.department}")
                st.write(f"**Working Days:** {emp.working_days}")
                st.write(f"**Days Present:** {emp.days_present}")
                pct = emp.calculate_percentage()
                st.progress(min(pct / 100, 1.0), text=f"Attendance: {pct:.2f}%")
                if pct >= 90:
                    st.success("Excellent")
                elif pct >= 75:
                    st.warning("Average")
                else:
                    st.error("Low attendance")

with tab_chart:
    st.bar_chart(df.set_index("Name")["Attendance (%)"])