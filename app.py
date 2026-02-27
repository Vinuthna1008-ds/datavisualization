import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Dynamic Data Visualization Dashboard")

st.title("📊 Dynamic Data Visualization Dashboard")

# Upload CSV
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("📂 Original Data Preview")
    st.dataframe(df.head())

    # Select columns to include
    st.subheader("🛠️ Select Columns to Include")
    selected_columns = st.multiselect(
        "Choose columns",
        df.columns.tolist(),
        default=df.columns.tolist()
    )

    if not selected_columns:
        st.warning("Please select at least one column.")
        st.stop()

    df = df[selected_columns]

    st.subheader("📄 Filtered Data Preview")
    st.dataframe(df.head())

    # Identify numeric columns
    numeric_columns = df.select_dtypes(include=['int64', 'float64']).columns.tolist()

    # Statistical Summary
    if numeric_columns:
        st.subheader("📈 Statistical Summary")

        selected_column = st.selectbox(
            "Select column for statistics",
            numeric_columns
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Sum", round(df[selected_column].sum(), 2))
        col2.metric("Average", round(df[selected_column].mean(), 2))
        col3.metric("Minimum", round(df[selected_column].min(), 2))
        col4.metric("Maximum", round(df[selected_column].max(), 2))

    # Chart Section
    st.subheader("📊 Generate Chart")

    chart_type = st.selectbox(
        "Select Chart Type",
        ["Line", "Bar", "Scatter", "Histogram"]
    )

    if chart_type == "Histogram":
        y_axis = st.selectbox("Select Column", numeric_columns)
    else:
        x_axis = st.selectbox("Select X-axis", df.columns.tolist())
        y_axis = st.selectbox("Select Y-axis", numeric_columns)

    if st.button("Generate Chart"):

        fig, ax = plt.subplots()

        if chart_type == "Line":
            ax.plot(df[x_axis], df[y_axis])

        elif chart_type == "Bar":
            ax.bar(df[x_axis], df[y_axis])

        elif chart_type == "Scatter":
            ax.scatter(df[x_axis], df[y_axis])

        elif chart_type == "Histogram":
            ax.hist(df[y_axis], bins=20)

        if chart_type != "Histogram":
            ax.set_xlabel(x_axis)

        ax.set_ylabel(y_axis)
        ax.set_title(f"{chart_type} Chart")

        st.pyplot(fig)

else:
    st.info("Please upload a CSV file to begin.")