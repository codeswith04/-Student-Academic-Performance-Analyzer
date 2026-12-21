
import streamlit as st
import pandas as pd
import plotly.express as px

# Page Setup
st.set_page_config(
    page_title="Student Performance Analyzer",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #23436b;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🎓 Student Academic Performance Analyzer")
st.caption("Analyze marks, attendance and study hours using Data Science.")

# Sample Data
if "students" not in st.session_state:
    st.session_state.students = pd.DataFrame({
        "Name": ["Aman", "Riya", "Rahul", "Priya", "Neha"],
        "Marks": [85, 90, 78, 95, 65],
        "Attendance": [90, 95, 80, 98, 70],
        "Study_Hours": [4, 6, 3, 7, 2]
    })

# Sidebar
st.sidebar.title("📋 Student Management")

menu = st.sidebar.selectbox(
    "Select Option",
    ["Dashboard", "Add Student", "Student Records", "Upload CSV", "Performance Analysis"]
)

df = st.session_state.students.copy()

# Performance Function
def get_performance(marks):
    if marks >= 75:
        return "Excellent"
    elif marks >= 50:
        return "Average"
    return "Needs Improvement"

# Add Student Page
if menu == "Add Student":

    st.header("➕ Add New Student")

    with st.form("student_form"):
        name = st.text_input("Student Name")
        marks = st.number_input("Marks", 0, 100, 75)
        attendance = st.number_input(
            "Attendance (%)", 0, 100, 80
        )
        hours = st.number_input(
            "Study Hours Per Day", 0.0, 24.0, 4.0
        )

        submit = st.form_submit_button("Add Student")

        if submit:
            if name.strip():
                new_data = pd.DataFrame([{
                    "Name": name.strip(),
                    "Marks": marks,
                    "Attendance": attendance,
                    "Study_Hours": hours
                }])

                st.session_state.students = pd.concat(
                    [st.session_state.students, new_data],
                    ignore_index=True
                )

                st.success("Student added successfully!")
            else:
                st.error("Please enter student name.")

# Student Records Page
elif menu == "Student Records":

    st.header("📚 Student Records")

    df["Performance"] = df["Marks"].apply(get_performance)

    search = st.text_input("Search Student")

    if search:
        df = df[
            df["Name"].str.contains(
                search, case=False, na=False
            )
        ]

    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download Student Report",
        csv,
        "student_report.csv",
        "text/csv"
    )
    
    
# CSV Upload Page
elif menu == "Upload CSV":

    st.header("📂 Upload Student Data")

    uploaded_file = st.file_uploader(
        "Upload your Student CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        uploaded_df = pd.read_csv(uploaded_file)

        st.success("CSV File Uploaded Successfully!")

        st.subheader("📊 Uploaded Student Data")

        st.dataframe(
            uploaded_df,
            use_container_width=True
        )

        st.subheader("📈 Data Summary")

        st.write(uploaded_df.describe())

        st.subheader("Missing Values")

        st.write(uploaded_df.isnull().sum())

        st.download_button(
            "Download Uploaded Data",
            uploaded_df.to_csv(index=False),
            "student_data_report.csv",
            "text/csv"
        )
        
# Performance Analysis Page
elif menu == "Performance Analysis":
    st.header("📊 Student Performance Analysis")

    df["Performance"] = df["Marks"].apply(get_performance)

    performance_count = df["Performance"].value_counts()

    # Performance Metrics
    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Excellent Students",
        performance_count.get("Excellent", 0)
    )

    c2.metric(
        "Average Students",
        performance_count.get("Average", 0)
    )

    c3.metric(
        "Needs Improvement",
        performance_count.get("Needs Improvement", 0)
    )

    st.divider()

    # Performance Pie Chart
    st.subheader("📈 Performance Distribution")

    fig = px.pie(
        df,
        names="Performance",
        title="Student Performance Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Student Details
    st.subheader("📚 Student Performance Details")

    st.dataframe(df, use_container_width=True)
    # Study Recommendations
st.subheader("💡 Student Study Recommendations")

for index, student in df.iterrows():

    st.write(f"**{student['Name']}**")

    if student["Marks"] < 50:
        st.warning("Focus more on studies and practice regularly.")

    elif student["Marks"] < 75:
        st.info("Revise your subjects and improve your study routine.")

    else:
        st.success("Good performance! Keep it up.")

    if student["Attendance"] < 75:
        st.write("⚠️ Try to improve your attendance.")

    if student["Study_Hours"] < 3:
        st.write("📚 Try to maintain a regular study schedule.")
        


# Dashboard Page
else:

    st.header("📊 Dashboard Overview")

    df["Performance"] = df["Marks"].apply(get_performance)

    # Metrics
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Students", len(df))
    c2.metric("Average Marks", f"{df['Marks'].mean():.1f}")
    c3.metric(
        "Average Attendance",
        f"{df['Attendance'].mean():.1f}%"
    )
    c4.metric(
        "Study Hours",
        f"{df['Study_Hours'].mean():.1f} hrs"
    )

    st.divider()

    # Marks Chart
    st.subheader("📈 Student Marks Analysis")

    fig1 = px.bar(
        df,
        x="Name",
        y="Marks",
        color="Performance",
        title="Marks of Students",
        text="Marks"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Study Hours vs Marks
    st.subheader("📚 Study Hours vs Academic Performance")

    fig2 = px.scatter(
        df,
        x="Study_Hours",
        y="Marks",
        color="Performance",
        size="Attendance",
        hover_name="Name",
        title="Relationship Between Study Hours and Marks"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Attendance Chart
    st.subheader("📅 Attendance Analysis")

    fig3 = px.bar(
        df,
        x="Name",
        y="Attendance",
        color="Attendance",
        title="Student Attendance Percentage"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # Correlation Heatmap
    st.subheader("🔥 Correlation Analysis")

    corr = df[
        ["Marks", "Attendance", "Study_Hours"]
    ].corr()

    fig4 = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu",
        zmin=-1,
        zmax=1,
        title="Correlation Heatmap"
    )

    st.plotly_chart(fig4, use_container_width=True)

    # Insights
    st.subheader("💡 Academic Performance Insights")

    study_corr = corr.loc["Marks", "Study_Hours"]
    attendance_corr = corr.loc["Marks", "Attendance"]

    st.write(
        f"Study Hours and Marks Correlation: {study_corr:.2f}"
    )

    st.write(
        f"Attendance and Marks Correlation: {attendance_corr:.2f}"
    )

    st.info(
        "Higher correlation indicates a stronger positive "
        "association. Correlation does not prove causation."
    )

    st.success("Academic Performance Analysis Completed!")
    
    # Low Attendance Alert
st.subheader("⚠️ Low Attendance Alert")

low_attendance = df[df["Attendance"] < 75]

if not low_attendance.empty:
    st.warning("Some students have attendance below 75%.")
    st.dataframe(low_attendance, use_container_width=True)
else:
    st.success("All students have attendance above 75%.")
    
