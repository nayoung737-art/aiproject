import streamlit as st
import pandas as pd
import plotly.express as px

# Set page configuration
st.set_page_config(page_title="Student Grades Dashboard", layout="wide")

# Title and description
st.title("📊 Student Grades Visualization Dashboard")
st.markdown("""
This dashboard visualizes the grades of students in Korean, English, Math, and Informatics.
The data is presented using interactive bar and line charts created with Plotly Express.
""")

# Data
data = {
    'name': ['lee', 'park', 'kim'],
    'grade': [2, 2, 2],
    'number': [1, 2, 3],
    'kor': [90, 88, 99],
    'eng': [91, 89, 99],
    'math': [81, 77, 99],
    'info': [100, 100, 100]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Display raw data
st.subheader("Raw Data")
st.dataframe(df)

# Bar Chart for Grades by Student
st.subheader("Bar Chart: Grades by Student")
fig_bar = px.bar(
    df,
    x='name',
    y=['kor', 'eng', 'math', 'info'],
    title="Student Grades Across Subjects",
    labels={'name': 'Student Name', 'value': 'Score', 'variable': 'Subject'},
    barmode='group',
    color_discrete_sequence=px.colors.qualitative.Plotly
)
fig_bar.update_layout(
    xaxis_title="Student Name",
    yaxis_title="Score",
    legend_title="Subject",
    template="plotly_white"
)
st.plotly_chart(fig_bar, use_container_width=True)

# Line Chart for Grades by Student
st.subheader("Line Chart: Grades by Student")
fig_line = px.line(
    df,
    x='name',
    y=['kor', 'eng', 'math', 'info'],
    title="Grade Trends Across Subjects",
    labels={'name': 'Student Name', 'value': 'Score', 'variable': 'Subject'},
    markers=True,
    color_discrete_sequence=px.colors.qualitative.Plotly
)
fig_line.update_layout(
    xaxis_title="Student Name",
    yaxis_title="Score",
    legend_title="Subject",
    template="plotly_white"
)
st.plotly_chart(fig_line, use_container_width=True)

# Summary Statistics
st.subheader("Summary Statistics")
st.write(df[['kor', 'eng', 'math', 'info']].describe())

# Sidebar for filtering
st.sidebar.header("Filter Options")
selected_subject = st.sidebar.multiselect(
    "Select Subjects to Display",
    options=['kor', 'eng', 'math', 'info'],
    default=['kor', 'eng', 'math', 'info']
)

if selected_subject:
    # Filtered Bar Chart
    st.subheader("Filtered Bar Chart: Selected Subjects")
    fig_filtered_bar = px.bar(
        df,
        x='name',
        y=selected_subject,
        title="Filtered Grades by Student",
        labels={'name': 'Student Name', 'value': 'Score', 'variable': 'Subject'},
        barmode='group',
        color_discrete_sequence=px.colors.qualitative.Plotly
    )
    fig_filtered_bar.update_layout(
        xaxis_title="Student Name",
        yaxis_title="Score",
        legend_title="Subject",
        template="plotly_white"
    )
    st.plotly_chart(fig_filtered_bar, use_container_width=True)
else:
    st.warning("Please select at least one subject to display the filtered chart.")

