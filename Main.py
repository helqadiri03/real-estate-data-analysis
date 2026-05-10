import streamlit as st
from css import load_css
from read_file import read_excel_file


st.set_page_config(page_title="Main page")
st.image("analyst.jpg", use_column_width=True)
load_css()
st.header("Welcome to Tanger Real Estate Data Analysis!")
st.write("""
         Welcome to our real estate data analysis platform. Here, you can upload, visualize, 
         and analyze real estate data to make informed decisions based on in-depth market analysis. 
         Use the tabs on the left to navigate between different features such as data visualization, 
         filtering data for sales or rentals, and more.
         """)

st.subheader("How to use this application")
st.write("""
          - **Upload Data**: Start by uploading your real estate data using the upload button below.
          - **Data Visualization**: Go to the visualization tab to see data distributions and trends.
          - **Data Filtering**: Use the filtering options under the sales and rental tabs to refine the displayed data.
          - **Analysis**: Observe the filtered results and analyze the data using the provided charts and statistics.
          """)

uploaded_file = st.file_uploader(
    "Upload an Excel dataset",
    type=["xlsx"],
    help="Upload a custom dataset or use the default Data_visual_clean.xlsx file provided in the repository."
)

if uploaded_file is not None:
    st.session_state["uploaded_file"] = uploaded_file
    st.success("File uploaded successfully!")
    try:
        df = read_excel_file(uploaded_file)
        st.subheader("Uploaded data preview")
        st.dataframe(df.head(10))
    except Exception as error:
        st.error(f"Unable to read the uploaded file: {error}")
else:
    st.info("No file uploaded. The application will use the default dataset on the other pages.")
    if st.button("Preview default dataset"):
        try:
            df = read_excel_file("Data_visual_clean.xlsx")
            st.subheader("Default dataset preview")
            st.dataframe(df.head(10))
        except Exception as error:
            st.error(f"Unable to read the default dataset: {error}")


