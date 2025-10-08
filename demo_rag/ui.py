import streamlit as st
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import Ollama
from langchain.text_splitter import CharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain_community.document_loaders import PyPDFLoader

# --- Configurazione pagina Streamlit ---
st.set_page_config(page_title="RAG PDF Chat (Locale)",
                   page_icon="📄", layout="wide")
st.title("📄 RAG PDF Chat - 100% Locale con Ollama + FAISS")

# --- Caricamento PDF ---
uploaded_file = st.file_uploader("Carica un file PDF", type=["pdf"])

if uploaded_file:
    # Salva temporaneamente il file PDF
    pdf_path = f"temp_{uploaded_file.name}"
    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Carica il PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    # Split documenti
    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = splitter.split_documents(documents)

    # Embeddings HuggingFace
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2")

    # Crea Vector Store
    db = FAISS.from_documents(docs, embeddings)
    FAISS.save_local(db, "pdf_db")
    retriever = db.as_retriever(
        search_type="similarity", search_kwargs={"k": 3})

    # LLM locale con Ollama
    llm = Ollama(model="mistral")

    # Chain RAG
    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever
    )

    # --- Chat UI ---
    st.subheader("💬 Chat con il tuo PDF")

    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    # Mostra cronologia chat
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Input utente
    if prompt := st.chat_input("Scrivi la tua domanda..."):
        # Mostra domanda
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Recupera risposta dal chain RAG
        response = qa.run(prompt)

        # Mostra risposta
        with st.chat_message("assistant"):
            st.markdown(response)
        st.session_state.messages.append(
            {"role": "assistant", "content": response})
else:
    st.info("⬆️ Carica un PDF per iniziare la chat")
