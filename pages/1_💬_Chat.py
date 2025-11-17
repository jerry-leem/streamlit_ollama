"""Chat page for Ollama Chat Application"""
import streamlit as st
from utils.ollama_client import (
    check_ollama_connection,
    get_available_models,
    chat_stream
)

# Page configuration
st.set_page_config(
    page_title="Chat - Ollama",
    page_icon="💬",
    layout="wide"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_model" not in st.session_state:
    st.session_state.selected_model = None

if "ollama_host" not in st.session_state:
    st.session_state.ollama_host = "http://localhost:11434"

# Page header
st.title("💬 Chat")
st.markdown("---")

# Sidebar - Model selection
with st.sidebar:
    st.header("⚙️ Chat 설정")

    # Check connection
    if not check_ollama_connection():
        st.error("❌ Ollama 서버에 연결할 수 없습니다.")
        st.info("Settings 페이지에서 서버 설정을 확인하세요.")
        st.stop()

    # Get available models
    models = get_available_models()

    if not models:
        st.warning("사용 가능한 모델이 없습니다.")
        st.info("Models 페이지에서 모델을 다운로드하세요.")
        st.stop()

    # Model selection
    model_names = [model.get('name', '') for model in models]

    # Set default model if not selected
    if st.session_state.selected_model is None or st.session_state.selected_model not in model_names:
        st.session_state.selected_model = model_names[0]

    selected_model = st.selectbox(
        "모델 선택",
        model_names,
        index=model_names.index(st.session_state.selected_model) if st.session_state.selected_model in model_names else 0
    )

    st.session_state.selected_model = selected_model

    st.markdown("---")

    # Display current model info
    st.info(f"**현재 모델:** {selected_model}")

    st.markdown("---")

    # Clear chat button
    if st.button("🗑️ 대화 내역 삭제", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    # Export chat button
    if st.session_state.messages:
        st.markdown("---")
        st.subheader("📥 대화 내보내기")

        chat_export = "\n\n".join([
            f"**{msg['role'].upper()}:**\n{msg['content']}"
            for msg in st.session_state.messages
        ])

        st.download_button(
            label="💾 텍스트로 저장",
            data=chat_export,
            file_name="chat_history.txt",
            mime="text/plain",
            use_container_width=True
        )

# Main chat area
st.subheader(f"🤖 {selected_model}와 대화하기")

# Display chat messages
chat_container = st.container()

with chat_container:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("메시지를 입력하세요..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with chat_container:
        with st.chat_message("user"):
            st.markdown(prompt)

    # Get assistant response
    with chat_container:
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""

            # Stream response
            for chunk in chat_stream(selected_model, st.session_state.messages):
                full_response += chunk
                message_placeholder.markdown(full_response + "▌")

            message_placeholder.markdown(full_response)

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})

# Instructions
if not st.session_state.messages:
    st.info("""
    👋 안녕하세요! AI 모델과 대화를 시작해보세요.

    **사용 방법:**
    1. 아래 입력창에 메시지를 입력하세요
    2. Enter 키를 누르거나 전송 버튼을 클릭하세요
    3. AI의 응답을 기다리세요

    **팁:**
    - 왼쪽 사이드바에서 다른 모델을 선택할 수 있습니다
    - 대화 내역을 삭제하거나 텍스트 파일로 내보낼 수 있습니다
    """)

# Footer
st.markdown("---")
st.caption(f"현재 사용 중인 모델: {selected_model} | 메시지 수: {len(st.session_state.messages)}")
