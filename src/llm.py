from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_core.prompts import ChatPromptTemplate


def create_llm():
    return ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )


def create_embeddings():
    return OllamaEmbeddings(
        model="nomic-embed-text"
    )


def create_prompt():
    return ChatPromptTemplate.from_template(
        """
        You are an AI assistant that answers questions
        about YouTube videos.

        Answer the question using ONLY the provided
        transcript context.

        If the answer is not available in the context,
        say that the information is not available
        in the transcript.

        Transcript context:
        {context}

        Question:
        {question}
        """
    )
