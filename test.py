import streamlit as st
from langchain_community.document_loaders import WebBaseLoader
from main import Chain
from utils import clean_text

def create_streamlit_app(llm, clean_text):
    st.title("Job description Simplfier")
    url_input = st.text_input("Enter a URl:",)
    submit_button = st.button("Submit")

    if submit_button:
        try:
            loader = WebBaseLoader([url_input])
            data = clean_text(loader.load().pop().page_content)
            jobs = llm.extract_jobs(data)

            st.write(jobs)
            
            for job in jobs:
                st.subheader(job.get("role", "Not Found"))

                st.write("### Experience")
                st.write(job.get("experience", "Not Found"))

                st.write("### Skills")
                st.write(", ".join(job.get("skills", [])))

                st.write("### Description")
                st.write(job.get("description", "Not Found"))

                st.divider()

        except Exception as e:
            st.error(f"An Error Occured: {e}")


if __name__ == "__main__":
    chain = Chain()
    st.set_page_config(layout="wide", page_title="Job description Simplfier")
    create_streamlit_app(chain, clean_text)

    