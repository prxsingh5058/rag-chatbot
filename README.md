# rag-chatbot

# StrengthsMasters AI Chatbot (RAG-Based)

## Overview

This project is a Retrieval-Augmented Generation (RAG) chatbot developed for StrengthsMasters.

The chatbot answers user questions by searching through company documents, website content, FAQs, and other knowledge sources. It uses semantic search to find relevant information and then generates responses using an AI language model.

---

# Project Structure

```text
RAG_Bot/
│
├── api.py                    # FastAPI API endpoint
├── main.py
├── requirements.txt
├── pyproject.toml
├── README.md
├── .env
│
├── data/
│   ├── pdf/                  # PDF documents for the knowledge base
│   └── text_files/           # Text documents for the knowledge base
│
├── faiss_store/
│   ├── faiss.index           # FAISS vector index
│   └── metadata.pkl          # Vector store metadata
│
├── frontend/
│   ├── index.html            # Chatbot user interface
│   ├── style.css             # Frontend styling
│   └── script.js             # Frontend functionality
│
├── src/
│   ├── app.py                # Builds and manages vector store
│   ├── data_loader.py        # Loads PDF and TXT files
│   ├── embedding.py          # Generates document embeddings
│   ├── vectorstore.py        # FAISS vector database operations
│   ├── search.py             # Semantic search and response generation
│   ├── __init__.py
│   └── __pycache__/
│
├── notebook/                 # Development/testing notebooks
└── .gitignore
```
Note: The .venv, __pycache__, and other automatically generated files/folders are not part of the application logic and may differ between systems.

---

# A Note on Project Structure

This project consists of two parts:

## Frontend (User Interface)

The frontend is the chatbot interface that users see and interact with. It is opened using **Live Server**.

**Files:**

```text
frontend/index.html
frontend/style.css
frontend/script.js
```

## Backend (AI Chatbot)

The backend is the chatbot engine that:

- Receives user questions
- Searches the knowledge base
- Retrieves relevant information
- Generates AI-powered responses

Start the backend using:

```bash
uvicorn api:app --reload
```

## Using the Chatbot

For the chatbot to work correctly, both the frontend and backend must be running.


# Quick Start

## Step 1: Install Required Software

Before running the project, install:

### 1. Python (Required)

Download and install Python. 
Python 3.13.x is recommended.

https://www.python.org/downloads/

### 2. Visual Studio Code

Download and install VS Code:

https://code.visualstudio.com/

### 3. Live Server Extension

In VS Code:

1. Open Extensions (Click extensions icon on the left sidebar. Looks like a square)
2. Search for **Live Server** by Ritwick Dey
3. Install the extension

This makes it easier to open and test the chatbot interface.

Alternatively, you can open the Extensions panel using the keyboard shortcut:

Windows: Ctrl + Shift + X, 
Mac: Cmd + Shift + X

---

# Opening the Project

1. Open Visual Studio Code.
2. Select **File → Open Folder**.
3. Open the project folder.
4. Open a terminal using the Terminal button at the top:

   **Terminal → New Terminal**

---

# Setting Up the API Key

This chatbot uses the Groq API to generate responses.

## Option 1: Free Groq API Key

For testing and light usage, a free Groq account may be sufficient.

## Option 2: Paid Groq API Key

For higher usage volumes, a paid Groq plan may be required.

Create a Groq account and generate an API key:

https://console.groq.com

---

## Create the Environment File

In the project root folder, create a 'file' named:

```text
.env
```

Add:

```env
GROQ_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual Groq API key.

---

# Installing Dependencies

This project uses **uv** for dependency management.

## Step 1: Install uv

Open a terminal and run:

```bash
pip install uv
```

## Step 2: Install Project Dependencies

Navigate to the project folder and run:

```bash
uv sync
```

This will automatically install all required packages and create the project environment.

The installation may take several minutes depending on your internet connection and system configuration.

## Required Dependencies

The project uses the following major libraries:

- FastAPI
- Uvicorn
- LangChain
- LangChain Community
- LangChain Groq
- FAISS
- ChromaDB
- Sentence Transformers
- PyMuPDF
- PyPDF
- Python Dotenv
- Groq

These dependencies are managed automatically through the project's configuration files (`pyproject.toml` and `uv.lock`), so manual installation is not required.

---

# Running the Chatbot

Start the FastAPI server:

```bash
uvicorn api:app --reload
```

If the server starts successfully, you should see messages similar to:

```text
INFO: Application startup complete.
INFO: Uvicorn running on http://127.0.0.1:8000
```

When the chatbot receives a message, additional log entries may appear in the terminal.

This indicates that the backend is running correctly.

**Note:** The first startup may take some time while the application loads and prepares the knowledge base. Do not close the terminal while the chatbot is in use.

# To Stop the Server:

Press ctrl + c

---

# How the Chatbot Works

Once the server is running:

1. In the VS Code file explorer, open the "frontend" folder.
2. Locate the index.html file.
3. Right-click on index.html.
4. Select Open with Live Server.
5. Your default web browser should open automatically and display the chatbot interface.

If Open with Live Server is not available, make sure the Live Server extension is installed and restart VS Code if necessary.

---

# Updating the Chatbot Knowledge Base

**Do this only if you want to update the knowledge base, add or delete documents.** 

The chatbot retrieves information from the documents stored in the `data` directory. Whenever documents are added, updated, or removed, the vector database must be rebuilt to ensure the chatbot uses the latest information.

The repository includes a pre-built FAISS vector database (faiss_store),
allowing the chatbot to run immediately after setup.

The vector database only needs to be rebuilt when the knowledge base documents change.

---

## Knowledge Base Structure

### PDF Documents

Store PDF files in:

```text
data/pdf/
```

Example:

```text
data/pdf/
├── Company_FAQ.pdf
├── Strengths_Report.pdf
└── New_Document.pdf
```

### Text Documents

Store text files in:

```text
data/text_files/
```

Example:

```text
data/text_files/
├── faq.txt
├── website_content.txt
└── new_information.txt
```

---

## Adding New Documents

### Add a PDF

1. Open the `data/pdf` folder.
2. Copy the new PDF file into the folder.

### Add a Text File

1. Open the `data/text_files` folder.
2. Copy the new `.txt` file into the folder.

---

## Updating Existing Documents

When information changes:

1. Replace the existing PDF or TXT file with the updated version.
2. Save the updated file in the same folder.

---

## Removing Documents

To remove information from the chatbot:

1. Delete the corresponding file from the appropriate folder.
2. Rebuild the vector database by following the steps below.

---

# Rebuilding the Vector Database

**After adding, updating, or removing documents, the vector database must be rebuilt.**

## Step 1: Delete Existing Vector Store Files

Open the `faiss_store` folder and delete the following files:

```text
faiss_store/faiss.index
faiss_store/metadata.pkl
```

## Step 2: Start the Application

Run the following command:

```bash
uvicorn api:app --reload
```

When the application starts, it will automatically process all documents in the `data` folder and create a new vector database.

---

## Important

Changes made to the documents will **not** be reflected in chatbot responses until the vector database has been rebuilt.

If the vector database is not rebuilt after modifying the knowledge base, the chatbot will continue using outdated information.

---

# Security Notes

## API Key Protection

Important:

* Do not share the `.env` file publicly.
* Do not upload API keys to GitHub.
* Do not place API keys inside website code.
* Store API keys only in environment variables.
* If an API key is accidentally exposed, revoke it and generate a new one.

---

# Current Project Status

This project is a working prototype and proof of concept.

The chatbot currently supports:

* Question answering
* Semantic search
* PDF and TXT document processing
* AI-generated responses
* Knowledge base updates
* Frontend chatbot interface

---

# Future Improvements

Possible future enhancements include:

* User authentication
* Analytics and usage tracking
* Conversation history
* Admin dashboard
* Automatic document uploads
* Automatic vector database updates
* Enhanced security and monitoring
* Production deployment infrastructure

---

# Website Integration

To make the chatbot available on a public website, a developer will need to:

1. Deploy the FastAPI backend to a server or cloud platform.
2. Configure the website to communicate with the chatbot API.
3. Securely store the Groq API key.
4. Maintain and update the knowledge base as needed.

This project provides the chatbot functionality and can serve as the foundation for website integration.

---
# How it Works

Documents
   ↓
Data Loader
   ↓
Chunking
   ↓
Embeddings
   ↓
FAISS Vector Store
   ↓
Semantic Search
   ↓
Groq LLM
   ↓
Answer

# Contact

For questions regarding setup, project structure, or project handover, please contact the project author.
