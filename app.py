import streamlit as st

from src.qa import build_retriever, answer_question


st.set_page_config(
    page_title="YouTube Q&A Assistant",
    page_icon="🎥"
)

st.title("🎥 AI-Powered YouTube Q&A Assistant")

st.write(
    "Paste a YouTube video URL and ask questions "
    "about its content."
)


if "retriever" not in st.session_state:
    st.session_state.retriever = None


video_url = st.text_input(
    "YouTube Video URL",
    placeholder="https://www.youtube.com/watch?v=..."
)


if st.button("Load Video"):

    if not video_url:
        st.warning("Please enter a YouTube URL.")

    else:
        try:
            with st.spinner("Processing video..."):

                retriever, chunk_count = build_retriever(
                    video_url
                )

                st.session_state.retriever = retriever

            st.success(
                f"Video processed successfully! "
                f"Created {chunk_count} chunks."
            )

        except Exception as e:
            st.error(f"Error processing video: {e}")


st.divider()


question = st.text_input(
    "Ask a question about the video",
    placeholder="What is the main idea of this video?"
)


if st.button("Ask Question"):

    if st.session_state.retriever is None:
        st.warning("Please load a video first.")

    elif not question:
        st.warning("Please enter a question.")

    else:

        try:
            with st.spinner("Generating answer..."):

                answer = answer_question(
                    st.session_state.retriever,
                    question
                )

            st.subheader("Answer")

            st.write(answer)

        except Exception as e:
            st.error(f"Error generating answer: {e}")
