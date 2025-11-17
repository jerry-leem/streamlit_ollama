"""Models management page for Ollama Chat Application"""
import streamlit as st
from utils.ollama_client import (
    check_ollama_connection,
    get_available_models,
    pull_model,
    delete_model,
    get_model_info
)
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Models - Ollama",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state
if "ollama_host" not in st.session_state:
    st.session_state.ollama_host = "http://localhost:11434"

# Page header
st.title("🤖 Model Management")
st.markdown("---")

# Check connection
if not check_ollama_connection():
    st.error("❌ Ollama 서버에 연결할 수 없습니다.")
    st.info("Settings 페이지에서 서버 설정을 확인하세요.")
    st.stop()

# Tabs
tab1, tab2 = st.tabs(["📦 설치된 모델", "⬇️ 모델 다운로드"])

# Tab 1: Installed Models
with tab1:
    st.subheader("설치된 모델 목록")

    # Refresh button
    col1, col2 = st.columns([6, 1])
    with col2:
        if st.button("🔄 새로고침", use_container_width=True):
            st.rerun()

    models = get_available_models()

    if not models:
        st.warning("설치된 모델이 없습니다. '모델 다운로드' 탭에서 모델을 다운로드하세요.")
    else:
        st.success(f"총 {len(models)}개의 모델이 설치되어 있습니다.")

        # Display models in expandable sections
        for model in models:
            model_name = model.get('name', 'Unknown')
            model_size = model.get('size', 0)
            size_gb = model_size / (1024**3)
            modified_at = model.get('modified_at', '')

            # Parse and format date
            try:
                if modified_at:
                    dt = datetime.fromisoformat(modified_at.replace('Z', '+00:00'))
                    formatted_date = dt.strftime('%Y-%m-%d %H:%M:%S')
                else:
                    formatted_date = 'Unknown'
            except:
                formatted_date = modified_at

            with st.expander(f"**{model_name}** ({size_gb:.2f} GB)", expanded=False):
                col1, col2 = st.columns([3, 1])

                with col1:
                    st.write(f"**크기:** {size_gb:.2f} GB")
                    st.write(f"**수정일:** {formatted_date}")

                    # Show detailed info button
                    if st.button(f"📋 상세 정보", key=f"info_{model_name}"):
                        with st.spinner("모델 정보를 가져오는 중..."):
                            info = get_model_info(model_name)
                            if info:
                                st.json(info)

                with col2:
                    # Delete button
                    if st.button("🗑️ 삭제", key=f"delete_{model_name}", use_container_width=True, type="primary"):
                        # Confirmation
                        st.session_state[f"confirm_delete_{model_name}"] = True

                    # Confirmation dialog
                    if st.session_state.get(f"confirm_delete_{model_name}", False):
                        st.warning(f"정말 '{model_name}' 모델을 삭제하시겠습니까?")
                        col_yes, col_no = st.columns(2)

                        with col_yes:
                            if st.button("예", key=f"yes_{model_name}"):
                                with st.spinner(f"'{model_name}' 모델을 삭제하는 중..."):
                                    if delete_model(model_name):
                                        st.success(f"'{model_name}' 모델이 삭제되었습니다.")
                                        del st.session_state[f"confirm_delete_{model_name}"]
                                        st.rerun()

                        with col_no:
                            if st.button("아니오", key=f"no_{model_name}"):
                                del st.session_state[f"confirm_delete_{model_name}"]
                                st.rerun()

# Tab 2: Download Models
with tab2:
    st.subheader("새 모델 다운로드")

    st.info("""
    **인기있는 모델들:**
    - `llama3.2` - Meta의 최신 Llama 모델
    - `llama3.2:1b` - 경량화된 1B 파라미터 모델
    - `llama3.1` - Meta의 Llama 3.1 모델
    - `mistral` - Mistral AI의 7B 모델
    - `phi3` - Microsoft의 경량 모델
    - `gemma2` - Google의 Gemma 2 모델
    - `qwen2.5` - Alibaba의 Qwen 모델
    - `codellama` - 코딩 특화 모델

    더 많은 모델은 [Ollama 라이브러리](https://ollama.ai/library)에서 확인하세요.
    """)

    # Model input
    model_to_download = st.text_input(
        "다운로드할 모델 이름을 입력하세요",
        placeholder="예: llama3.2, mistral, phi3",
        help="모델 이름 또는 태그를 포함한 전체 이름을 입력하세요 (예: llama3.2:1b)"
    )

    # Download button
    if st.button("⬇️ 모델 다운로드", type="primary", disabled=not model_to_download):
        if model_to_download:
            st.info(f"'{model_to_download}' 모델을 다운로드하는 중...")

            # Progress container
            progress_text = st.empty()
            progress_bar = st.progress(0)

            try:
                progress_messages = []
                for progress in pull_model(model_to_download):
                    progress_messages.append(progress)
                    progress_text.text(progress)

                    # Update progress bar (simplified)
                    if progress_messages:
                        progress_value = min(len(progress_messages) * 0.1, 1.0)
                        progress_bar.progress(progress_value)

                progress_bar.progress(1.0)
                st.success(f"✅ '{model_to_download}' 모델 다운로드가 완료되었습니다!")

                # Show button to go to installed models
                if st.button("📦 설치된 모델 보기"):
                    st.rerun()

            except Exception as e:
                st.error(f"모델 다운로드 중 오류가 발생했습니다: {str(e)}")

    st.markdown("---")

    # Quick download buttons for popular models
    st.subheader("빠른 다운로드")
    st.caption("인기있는 모델을 클릭 한 번으로 다운로드하세요")

    col1, col2, col3, col4 = st.columns(4)

    popular_models = [
        ("llama3.2:1b", "Llama 3.2 1B"),
        ("llama3.2", "Llama 3.2"),
        ("mistral", "Mistral 7B"),
        ("phi3", "Phi-3"),
        ("gemma2:2b", "Gemma 2 2B"),
        ("qwen2.5:0.5b", "Qwen 2.5 0.5B"),
        ("codellama", "Code Llama"),
        ("llama3.1", "Llama 3.1")
    ]

    for idx, (model_tag, model_label) in enumerate(popular_models):
        col = [col1, col2, col3, col4][idx % 4]
        with col:
            if st.button(f"⬇️ {model_label}", key=f"quick_{model_tag}", use_container_width=True):
                st.session_state.quick_download_model = model_tag
                st.rerun()

    # Handle quick download
    if "quick_download_model" in st.session_state:
        model_to_quick_download = st.session_state.quick_download_model
        del st.session_state.quick_download_model

        st.info(f"'{model_to_quick_download}' 모델을 다운로드하는 중...")

        progress_text = st.empty()
        progress_bar = st.progress(0)

        try:
            progress_messages = []
            for progress in pull_model(model_to_quick_download):
                progress_messages.append(progress)
                progress_text.text(progress)

                if progress_messages:
                    progress_value = min(len(progress_messages) * 0.1, 1.0)
                    progress_bar.progress(progress_value)

            progress_bar.progress(1.0)
            st.success(f"✅ '{model_to_quick_download}' 모델 다운로드가 완료되었습니다!")

            if st.button("📦 설치된 모델 보기"):
                st.rerun()

        except Exception as e:
            st.error(f"모델 다운로드 중 오류가 발생했습니다: {str(e)}")

# Footer
st.markdown("---")
st.caption("Ollama 모델 관리 페이지")
