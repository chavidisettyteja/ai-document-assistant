import os

from openai import OpenAI

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

load_dotenv()


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FAISS_PATH = os.path.join(BASE_DIR, "faiss_index")


client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def get_embeddings():

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def process_pdf(pdf_path):

    print("Loading PDF...")

    loader = PyPDFLoader(pdf_path)

    docs = loader.load()

    print(f"Pages Loaded: {len(docs)}")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(docs)

    print(f"Chunks Created: {len(chunks)}")

    embeddings = get_embeddings()

    db = FAISS.from_documents(
        chunks,
        embeddings
    )

    db.save_local(FAISS_PATH)

    print("Vector Database Saved")

    return True


# def ask_ai(question):

    print("Question:", question)

    embeddings = get_embeddings()

    db = FAISS.load_local(
        FAISS_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    docs = db.similarity_search(
        question,
        k=3
    )

    context = ""

    for doc in docs:

        context += doc.page_content
        context += "\n\n"

    print("Retrieved Context Length:", len(context))

    prompt = f"""
You are a document assistant.

Answer ONLY from the supplied context.

If the answer does not exist in the context,
respond exactly:

Not found in uploaded document.

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="meta-llama/llama-3.3-70b-instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    answer = response.choices[0].message.content

    return {
        "answer": answer,
        "sources": context
    }



def ask_ai(question):

    embeddings = get_embeddings()

    db = FAISS.load_local(
        FAISS_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    docs_with_scores = db.similarity_search_with_score(
        question,
        k=3
    )

    if len(docs_with_scores) > 0:

        best_score = docs_with_scores[0][1]

        print("Best Score:", best_score)

        # If score is good, use PDF
        if best_score < 1.0:

            context = ""

            for doc, score in docs_with_scores:
                context += doc.page_content + "\n\n"

            prompt = f"""
Answer using the document context.

Context:
{context}

Question:
{question}
"""

            response = client.chat.completions.create(
                model="meta-llama/llama-3.3-70b-instruct",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            return {
                "answer": response.choices[0].message.content,
                "sources": context,
                "source_type": "PDF"
            }

    # =====================
    # FALLBACK TO LLM
    # =====================

    response = client.chat.completions.create(
        model="meta-llama/llama-3.3-70b-instruct",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return {
        "answer": response.choices[0].message.content,
        "sources": "Answered using LLM knowledge",
        "source_type": "LLM"
    }