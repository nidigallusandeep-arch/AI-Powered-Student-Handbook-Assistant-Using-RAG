# 🎓 AI-Powered Student Handbook Assistant Using RAG

An AI-powered question-answering application that helps students access academic information from student handbook documents using Retrieval-Augmented Generation (RAG).

## 🚀 Live Demo

[Click here to access the application](https://ai-powered-student-handbook-assistant-using-rag-b4rw2dkhypaave.streamlit.app/)

## 📌 Project Overview

Students often struggle to find specific information in lengthy academic handbook documents.

This project solves this problem by providing an AI-powered assistant that retrieves relevant information from handbook documents and generates clear, accurate and context-based answers.

The system uses LangChain, Hugging Face Embeddings, ChromaDB and Groq LLM to implement a RAG pipeline.

## 🎯 Project Objectives

- Simplify access to academic information.
- Reduce manual document searching.
- Generate context-based answers.
- Reduce AI hallucinations.
- Provide relevant source documents.
- Improve the student support experience.

## ✨ Key Features

- AI-powered question answering
- Markdown document processing
- Semantic similarity search
- Context-based answer generation
- Source document identification
- Retrieved context visualization
- Out-of-scope question handling
- Interactive Streamlit interface
- Cloud deployment

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | RAG pipeline development |
| LCEL | Chain construction |
| Hugging Face | Text embeddings |
| ChromaDB | Vector database |
| Groq API | LLM integration |
| GPT-OSS-120B | Answer generation |
| Streamlit | Web application |
| GitHub | Version control |
| Streamlit Cloud | Application deployment |

## 🧠 RAG Architecture

```text
Student Handbook Documents
           ↓
     Document Loader
           ↓
      Text Splitter
           ↓
  Hugging Face Embeddings
           ↓
     Chroma Vector DB
           ↓
       User Question
           ↓
        Retriever
           ↓
     Relevant Context
           ↓
     Prompt Template
           ↓
        Groq LLM
           ↓
   Answer + Source Documents
```

## ⚙️ How It Works

1. Load student handbook documents using DirectoryLoader.
2. Split documents into smaller chunks using RecursiveCharacterTextSplitter.
3. Convert text chunks into numerical vectors using Hugging Face Embeddings.
4. Store the embeddings in ChromaDB.
5. Accept a question from the user.
6. Retrieve relevant document chunks using similarity search.
7. Send the retrieved context and question to the LLM.
8. Generate an answer based on the supplied context.
9. Display the answer, source documents and retrieved context.

## 📂 Project Structure

```text
Student_Handbook_RAG/
│
├── app.py
├── rag_pipeline.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
├── AI_powered_student_handbook_assistant.ipynb
│
└── student_handbook_data/
    ├── 01_academic_calendar.md
    ├── 02_attendance_policy.md
    ├── 03_examination_rules.md
    ├── 04_fees_and_scholarships.md
    └── 05_student_support_and_contacts.md
```

## 📊 RAG Configuration

| Component | Configuration |
|---|---|
| Document format | Markdown |
| Text splitter | RecursiveCharacterTextSplitter |
| Chunk size | 700 |
| Chunk overlap | 120 |
| Embedding model | all-MiniLM-L6-v2 |
| Vector database | ChromaDB |
| Search type | Similarity search |
| Top K | 4 |
| LLM | openai/gpt-oss-120b |
| Temperature | 0 |

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nidigallusandeep-arch/AI-Powered-Student-Handbook-Assistant-Using-RAG.git
```

### 2. Navigate to the project directory

```bash
cd AI-Powered-Student-Handbook-Assistant-Using-RAG
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/keys).

Never upload your `.env` file or API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 💬 Sample Questions

- What is the minimum attendance requirement?
- What are the fee payment rules?
- How can I apply for a scholarship?
- What are the examination rules?
- How can I apply for re-evaluation?
- Who should I contact for academic problems?

## 📝 Sample Output

**Question:** What are the fee payment rules?

**Answer:** Students must pay tuition and other approved fees by the specified due date. Late payments may attract a fine if mentioned in the official notice. Students facing payment difficulties should contact the Accounts Office before the deadline.

**Relevant Source:** `04_fees_and_scholarships.md`

## 🛡️ Hallucination Control

The application is designed to generate answers using the retrieved handbook context.

If the required information is unavailable, the application is instructed to respond:

> The supplied handbook documents do not contain this information.

This approach helps reduce unsupported AI-generated answers.

## 🌍 Real-World Applications

- Educational institutions
- Student support chatbots
- University information systems
- Employee handbook assistants
- HR policy assistants
- Corporate knowledge management
- Document-based customer support

## 🔮 Future Enhancements

- PDF and Word document support
- Conversational memory
- Multilingual question answering
- Advanced retrieval and reranking
- Voice-based interaction
- Real-time handbook updates
- User authentication
- RAG evaluation metrics

## ⚠️ Limitations

- Answer quality depends on the supplied documents.
- Similarity search may retrieve irrelevant chunks.
- The application requires internet access and a valid Groq API key.
- AI-generated answers should be verified for important academic decisions.

## 📚 Dataset Disclaimer

The handbook documents are illustrative educational materials for the fictional Northstar Institute of Technology. This application is developed for learning and demonstration purposes.

## 👨‍💻 Author

**Nidigallu Sandeep**

- [GitHub Profile](https://github.com/nidigallusandeep-arch)
- [Project Repository](https://github.com/nidigallusandeep-arch/AI-Powered-Student-Handbook-Assistant-Using-RAG)
- [Live Application](https://ai-powered-student-handbook-assistant-using-rag-b4rw2dkhypaave.streamlit.app/)

## ⭐ Support

If you find this project useful, consider giving the repository a star.

---

**Built using Python, LangChain, RAG, Generative AI and Streamlit.**
