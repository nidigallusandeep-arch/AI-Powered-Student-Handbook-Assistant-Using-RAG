import streamlit as st
from rag_pipeline import ask_handbook

st.set_page_config(
    page_title="Student Handbook Assistant",
    page_icon="🎓"
)

st.title("🎓 Student Handbook Assistant")

st.write("Ask questions about academic policies, attendance, exams and fees.")

question = st.text_input("Enter your question")

if st.button("Get Answer"):

    if question.strip():

        with st.spinner("Searching documents..."):

            answer, sources, evidence = ask_handbook(question)

        st.subheader("Answer")
        st.write(answer)

        st.subheader("Source Documents")

        for source in sources:
            st.write(source)

        with st.expander("View Retrieved Context"):

            for doc in evidence:
                st.write(doc.page_content)

    else:
        st.warning("Please enter a question.")