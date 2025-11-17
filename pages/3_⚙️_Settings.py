"""Settings page for Ollama Chat Application"""
import streamlit as st
from utils.ollama_client import check_ollama_connection
import requests

# Page configuration
st.set_page_config(
    page_title="Settings - Ollama",
    page_icon="⚙️",
    layout="wide"
)

# Initialize session state
if "ollama_host" not in st.session_state:
    st.session_state.ollama_host = "http://localhost:11434"

if "theme" not in st.session_state:
    st.session_state.theme = "light"

# Page header
st.title("⚙️ Settings")
st.markdown("---")

# Tabs
tab1, tab2, tab3 = st.tabs(["🔌 서버 설정", "🎨 앱 설정", "ℹ️ 정보"])

# Tab 1: Server Settings
with tab1:
    st.subheader("Ollama 서버 설정")

    st.info("""
    **Ollama 서버 연결 설정**

    기본적으로 Ollama는 `http://localhost:11434`에서 실행됩니다.
    다른 호스트나 포트를 사용하는 경우 아래에서 변경할 수 있습니다.
    """)

    # Host input
    new_host = st.text_input(
        "Ollama 서버 주소",
        value=st.session_state.ollama_host,
        placeholder="http://localhost:11434",
        help="Ollama 서버의 전체 URL을 입력하세요 (예: http://localhost:11434)"
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("💾 저장", type="primary", use_container_width=True):
            st.session_state.ollama_host = new_host
            st.success(f"✅ 서버 주소가 '{new_host}'로 저장되었습니다.")
            st.rerun()

    with col2:
        if st.button("🔄 기본값 복원", use_container_width=True):
            st.session_state.ollama_host = "http://localhost:11434"
            st.success("✅ 기본 서버 주소로 복원되었습니다.")
            st.rerun()

    st.markdown("---")

    # Connection test
    st.subheader("연결 테스트")

    col1, col2 = st.columns([3, 1])

    with col1:
        st.write(f"**현재 서버:** `{st.session_state.ollama_host}`")

    with col2:
        if st.button("🔍 테스트", use_container_width=True):
            with st.spinner("연결 테스트 중..."):
                if check_ollama_connection():
                    st.success("✅ 연결 성공!")

                    # Try to get server version
                    try:
                        response = requests.get(f"{st.session_state.ollama_host}/api/version")
                        if response.status_code == 200:
                            version_info = response.json()
                            st.info(f"Ollama 버전: {version_info.get('version', 'Unknown')}")
                    except:
                        pass
                else:
                    st.error("❌ 연결 실패")
                    st.warning("""
                    **해결 방법:**
                    1. Ollama가 설치되어 있는지 확인하세요
                    2. Ollama 서비스가 실행 중인지 확인하세요 (`ollama serve`)
                    3. 방화벽 설정을 확인하세요
                    4. 서버 주소가 올바른지 확인하세요
                    """)

    st.markdown("---")

    # Ollama installation guide
    with st.expander("📚 Ollama 설치 가이드"):
        st.markdown("""
        **Ollama 설치 방법:**

        **macOS / Linux:**
        ```bash
        curl -fsSL https://ollama.ai/install.sh | sh
        ```

        **Windows:**
        [Ollama 다운로드 페이지](https://ollama.ai/download)에서 설치 파일을 다운로드하세요.

        **설치 후:**
        ```bash
        # Ollama 서비스 시작
        ollama serve

        # 모델 다운로드 (예: Llama 3.2)
        ollama pull llama3.2
        ```

        **더 많은 정보:**
        - [Ollama 공식 웹사이트](https://ollama.ai)
        - [Ollama GitHub](https://github.com/ollama/ollama)
        """)

# Tab 2: App Settings
with tab2:
    st.subheader("애플리케이션 설정")

    st.info("앱의 동작과 표시 방식을 설정합니다.")

    # Chat settings
    st.markdown("### 💬 채팅 설정")

    # Auto-scroll
    auto_scroll = st.checkbox(
        "자동 스크롤",
        value=st.session_state.get("auto_scroll", True),
        help="새 메시지가 추가될 때 자동으로 스크롤합니다."
    )
    st.session_state.auto_scroll = auto_scroll

    # Show timestamps
    show_timestamps = st.checkbox(
        "타임스탬프 표시",
        value=st.session_state.get("show_timestamps", False),
        help="각 메시지의 생성 시간을 표시합니다."
    )
    st.session_state.show_timestamps = show_timestamps

    # Message limit
    message_limit = st.slider(
        "채팅 기록 제한",
        min_value=10,
        max_value=200,
        value=st.session_state.get("message_limit", 100),
        step=10,
        help="저장할 최대 메시지 수"
    )
    st.session_state.message_limit = message_limit

    st.markdown("---")

    # Model settings
    st.markdown("### 🤖 모델 설정")

    # Default temperature (if we want to add this feature later)
    temperature = st.slider(
        "기본 Temperature",
        min_value=0.0,
        max_value=2.0,
        value=st.session_state.get("temperature", 0.7),
        step=0.1,
        help="높을수록 더 창의적이지만 일관성이 떨어질 수 있습니다."
    )
    st.session_state.temperature = temperature

    st.caption("Note: Temperature 설정은 향후 업데이트에서 적용될 예정입니다.")

    st.markdown("---")

    # Reset all settings
    if st.button("🔄 모든 설정 초기화", type="secondary"):
        # Reset to defaults
        st.session_state.ollama_host = "http://localhost:11434"
        st.session_state.auto_scroll = True
        st.session_state.show_timestamps = False
        st.session_state.message_limit = 100
        st.session_state.temperature = 0.7

        st.success("✅ 모든 설정이 초기화되었습니다.")
        st.rerun()

# Tab 3: Information
with tab3:
    st.subheader("애플리케이션 정보")

    st.markdown("""
    ### 🤖 Ollama Chat Application

    로컬 Ollama 서버를 사용하여 AI 모델과 채팅할 수 있는 웹 애플리케이션입니다.

    **주요 기능:**
    - 💬 실시간 스트리밍 채팅
    - 🤖 여러 모델 관리 및 다운로드
    - ⚙️ 유연한 서버 설정
    - 📥 채팅 내역 내보내기

    **기술 스택:**
    - [Streamlit](https://streamlit.io) - 웹 인터페이스
    - [Ollama](https://ollama.ai) - 로컬 LLM 서버
    - Python 3.8+

    **버전 정보:**
    - Streamlit: 1.51
    - Ollama Python Library: 0.3.1
    """)

    st.markdown("---")

    # System info
    st.markdown("### 📊 시스템 정보")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Streamlit 버전", "1.51")
        st.metric("Python 버전", "3.8+")

    with col2:
        st.metric("Ollama 서버", st.session_state.ollama_host)
        connection_status = "🟢 연결됨" if check_ollama_connection() else "🔴 연결 안됨"
        st.metric("연결 상태", connection_status)

    st.markdown("---")

    # Links
    st.markdown("### 🔗 유용한 링크")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("[📚 Ollama 문서](https://github.com/ollama/ollama/blob/main/docs)")

    with col2:
        st.markdown("[🤖 모델 라이브러리](https://ollama.ai/library)")

    with col3:
        st.markdown("[💻 Streamlit 문서](https://docs.streamlit.io)")

    st.markdown("---")

    # License and credits
    st.markdown("""
    ### 📝 라이선스

    이 프로젝트는 오픈소스이며 MIT 라이선스를 따릅니다.

    **제작:**
    - Powered by Streamlit and Ollama
    - Created with Claude Code
    """)

# Footer
st.markdown("---")
st.caption("Ollama Chat Application v1.0")
