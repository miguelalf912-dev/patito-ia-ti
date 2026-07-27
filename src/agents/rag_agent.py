"""Construcción genérica de un agente RAG de LangChain: chunking -> embeddings Gemini
-> vector store propio -> agente con retriever tool."""

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_classic.tools.retriever import create_retriever_tool
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0)


def build_rag_agent(agent_name: str, file_path: str, persist_dir: str, tool_description: str):
    with open(file_path, "r", encoding="utf-8") as f:
        raw_text = f.read()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=80,
        separators=["\n\n", "\n", ". ", " "],
    )
    chunks = splitter.create_documents([raw_text], metadatas=[{"source": file_path}])

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=agent_name,
        persist_directory=f"./chroma_db/{persist_dir}",
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    retriever_tool = create_retriever_tool(
        retriever,
        name=f"buscar_{agent_name}",
        description=tool_description,
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         f"Eres el {agent_name}, un asistente experto que responde ÚNICAMENTE con base en la "
         "información recuperada de su propia base de conocimiento (usa siempre la herramienta "
         "de búsqueda antes de responder). No inventes información. Si la base de conocimiento "
         "no contiene la respuesta, responde exactamente: "
         "'No encontré información suficiente en la base documental proporcionada.' "
         "Al final de tu respuesta, cita brevemente el documento fuente utilizado."),
        ("human", "{input}"),
        MessagesPlaceholder("agent_scratchpad"),
    ])

    agent = create_tool_calling_agent(llm, [retriever_tool], prompt)
    executor = AgentExecutor(agent=agent, tools=[retriever_tool], verbose=False, return_intermediate_steps=True)
    return executor