from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_community.document_loaders import Docx2txtLoader
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
import re

load_dotenv()  # Load environment variables from .env file

# =========================
# LOAD DOCX
# =========================

loader = Docx2txtLoader("QB.docx")

docs = loader.load()

# Full extracted text
text = docs[0].page_content

# =========================
# SPLIT INTO UNITS
# =========================

# Matches:
# Unit I – Data Warehouse Basics
# Unit II – Storage and Architecture of Data Warehouse

unit_pattern = r"(Unit\s+[IVX]+\s+–\s+.*?)(?=Unit\s+[IVX]+\s+–|Self-Study|$)"

unit_matches = re.finditer(unit_pattern, text, re.DOTALL)

documents = []

# =========================
# PROCESS EACH UNIT
# =========================

for unit_match in unit_matches:

    unit_text = unit_match.group(0)

    # Extract unit title
    title_match = re.search(r"(Unit\s+[IVX]+\s+–\s+.*)", unit_text)

    if not title_match:
        continue

    unit_title = title_match.group(1).split("\n")[0].strip()

    # =========================
    # EXTRACT QUESTIONS
    # =========================

    # Pattern:
    # Q1
    # [Remember]
    # Define ...

    question_pattern = (
        r"(Q\d+)\s*"
        r"\[(.*?)\]\s*"
        r"(.*?)(?=Q\d+\s*\[|$)"
    )

    questions = re.findall(
        question_pattern,
        unit_text,
        re.DOTALL
    )

    # =========================
    # CREATE DOCUMENT CHUNKS
    # =========================

    for q_no, bloom_level, question_text in questions:

        clean_question = " ".join(
            question_text.split()
        )

        chunk = Document(
            page_content=clean_question,
            metadata={
                "unit": unit_title,
                "question_no": q_no,
                "bloom_level": bloom_level
            }
        )

        documents.append(chunk)
    
print(f"Processed {len(documents)} question chunks from the document.")

# ==========================================
# EMBEDDING MODEL
# ==========================================

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# ==========================================
# CREATE CHROMA VECTOR DATABASE
# ==========================================

vectorstore = Chroma.from_documents(
    documents=documents,          # your chunked documents
    embedding=embeddings,
    persist_directory="./chroma_db"
)


# ==========================================
# CREATE RETRIEVER
# ==========================================

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 5}
)

# ==========================================
# LOAD LLM
# ==========================================

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

# ==========================================
# CHAT MEMORY
# ==========================================

chat_history = [
    SystemMessage(
        content="""
        You are an intelligent university exam preparation assistant.

        Rules:
        - Answer from retrieved context whenever possible.
        - Support follow-up questions.
        - Explain concepts clearly.
        - Generate exam-oriented answers.
        - Match Bloom cognitive levels if mentioned.
        - If context is missing, use your own reasoning carefully.
        """
    )
]

# ==========================================
# PROMPT TEMPLATE
# ==========================================

prompt_template = ChatPromptTemplate.from_template(
    """
    You are a university exam preparation assistant.

    Previous Conversation:
    {chat_history}

    Retrieved Context:
    {context}

    User Question:
    {question}

    Instructions:
    - Answer in proper university exam format
    - Use headings and bullet points
    - Explain concepts clearly
    - Support follow-up questions
    - Use retrieved context first
    - If context is insufficient, use your own knowledge carefully

    Final Answer:
    """
)

# ==========================================
# CHAT LOOP
# ==========================================

print("RAG Exam Chatbot Started")
print("Type 'exit' to stop\n")

while True:

    query = input("You: ")

    if query.strip().lower() == "exit":
        print("Exiting chat. Goodbye!")
        break

    # ==========================================
    # RETRIEVE DOCUMENTS
    # ==========================================

    retrieved_docs = retriever.invoke(query)

    context = "\n\n".join([
    f"""
    Unit: {doc.metadata.get("unit")}
    Question No: {doc.metadata.get("question_no")}
    Bloom Level: {doc.metadata.get("bloom_level")}

    Content:
    {doc.page_content}
    """
    for doc in retrieved_docs
    ])

    # ==========================================
    # FORMAT CHAT HISTORY
    # ==========================================

    history_text = ""

    for msg in chat_history:

        if isinstance(msg, HumanMessage):
            history_text += f"Human: {msg.content}\n"

        elif isinstance(msg, AIMessage):
            history_text += f"AI: {msg.content}\n"

    # ==========================================
    # CREATE PROMPT
    # ==========================================

    messages = prompt_template.format_messages(
    chat_history=history_text,
    context=context,
    question=query
    )

    # ==========================================
    # LLM RESPONSE
    # ==========================================

    response = llm.invoke(messages)

    # ==========================================
    # SAVE MEMORY
    # ==========================================

    chat_history.append(
        HumanMessage(content=query)
    )

    chat_history.append(
        AIMessage(content=response.content)
    )

    # ==========================================
    # OUTPUT
    # ==========================================

    print("\nBot:\n")

    print(response.content)

    print("\n" + "=" * 60 + "\n")
