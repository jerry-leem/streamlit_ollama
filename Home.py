"""Streamlit Ollama Chat Application - Home Page"""
import streamlit as st
from utils.ollama_client import check_ollama_connection, get_available_models

# Page configuration
st.set_page_config(
    page_title="Ollama Chat App",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "ollama_host" not in st.session_state:
    st.session_state.ollama_host = "http://localhost:11434"

if "selected_model" not in st.session_state:
    st.session_state.selected_model = None

# Main page content
st.title("🤖 Ollama Chat Application")
st.markdown("---")

st.markdown("""
### 환영합니다!

이 애플리케이션은 로컬 Ollama 서버를 사용하여 AI 모델과 채팅할 수 있는 웹 인터페이스입니다.

#### 주요 기능:
- 💬 **Chat**: 선택한 모델과 실시간 대화
- 🤖 **Models**: 설치된 모델 관리 및 새 모델 다운로드
- ⚙️ **Settings**: Ollama 서버 설정 및 앱 환경 설정

#### 시작하기:
1. 왼쪽 사이드바에서 원하는 페이지를 선택하세요
2. Settings 페이지에서 Ollama 서버 연결을 확인하세요
3. Models 페이지에서 사용할 모델을 확인하거나 다운로드하세요
4. Chat 페이지에서 대화를 시작하세요!
""")

st.markdown("---")

# Connection status
st.subheader("📡 연결 상태")

col1, col2 = st.columns(2)

with col1:
    st.info(f"**Ollama Host:** `{st.session_state.ollama_host}`")

with col2:
    if st.button("🔄 연결 확인", use_container_width=True):
        with st.spinner("연결 확인 중..."):
            if check_ollama_connection():
                st.success("✅ Ollama 서버에 연결되었습니다!")
            else:
                st.error("❌ Ollama 서버에 연결할 수 없습니다.")

# Available models
st.markdown("---")
st.subheader("🤖 사용 가능한 모델")

if check_ollama_connection():
    models = get_available_models()
    if models:
        st.success(f"총 {len(models)}개의 모델이 설치되어 있습니다.")

        # Display models in a grid
        cols = st.columns(3)
        for idx, model in enumerate(models):
            with cols[idx % 3]:
                model_name = model.get('name', 'Unknown')
                model_size = model.get('size', 0)
                size_gb = model_size / (1024**3)

                st.info(f"""
**{model_name}**
크기: {size_gb:.2f} GB
                """)
    else:
        st.warning("설치된 모델이 없습니다. Models 페이지에서 모델을 다운로드하세요.")
else:
    st.error("Ollama 서버에 연결할 수 없습니다. Settings 페이지에서 설정을 확인하세요.")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>Powered by <a href='https://ollama.ai' target='_blank'>Ollama</a> and <a href='https://streamlit.io' target='_blank'>Streamlit</a></p>
</div>
""", unsafe_allow_html=True)
