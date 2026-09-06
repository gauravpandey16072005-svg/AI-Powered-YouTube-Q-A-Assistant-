from langchain_chroma import Chroma

from src.youtube import get_transcript
from src.processing import split_transcript
from src.llm import create_embeddings, create_llm, create_prompt


def build_retriever(video_url: str):
    transcript = get_transcript(video_url)

    chunks = split_transcript(transcript)

    embeddings = create_embeddings()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 4}
    )

    return retriever, len(chunks)


def answer_question(retriever, question: str):
    documents = retriever.invoke(question)

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    llm = create_llm()
    prompt = create_prompt()

    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return response.content
