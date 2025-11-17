# 🤖 Ollama Chat Application

Streamlit을 사용하여 로컬 Ollama 모델과 채팅할 수 있는 웹 애플리케이션입니다.

## ✨ 주요 기능

- 💬 **실시간 채팅**: 선택한 AI 모델과 실시간 스트리밍 대화
- 🤖 **모델 관리**: 여러 모델 설치, 삭제 및 정보 확인
- ⬇️ **모델 다운로드**: 인기있는 모델들을 클릭 한 번으로 다운로드
- ⚙️ **설정 관리**: Ollama 서버 주소 및 앱 설정 커스터마이징
- 📥 **대화 내보내기**: 채팅 내역을 텍스트 파일로 저장
- 🎨 **멀티페이지 구조**: 직관적인 네비게이션

## 📋 요구사항

- Python 3.8 이상
- Ollama (로컬 설치 필요)

## 🚀 설치 방법

### 1. Ollama 설치

먼저 시스템에 Ollama를 설치해야 합니다:

**macOS / Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
[Ollama 다운로드 페이지](https://ollama.ai/download)에서 설치 파일을 다운로드하세요.

### 2. Ollama 서비스 시작

```bash
ollama serve
```

### 3. 모델 다운로드 (선택사항)

```bash
# 예: Llama 3.2 모델 다운로드
ollama pull llama3.2

# 또는 경량 모델
ollama pull llama3.2:1b
```

> **참고**: 앱 내의 Models 페이지에서도 모델을 다운로드할 수 있습니다.

### 4. Python 의존성 설치

```bash
pip install -r requirements.txt
```

## 🎯 실행 방법

```bash
streamlit run Home.py
```

브라우저가 자동으로 열리며 `http://localhost:8501`에서 앱에 접속할 수 있습니다.

## 📁 프로젝트 구조

```
streamlit_ollama/
├── Home.py                 # 메인 홈 페이지
├── pages/
│   ├── 1_💬_Chat.py       # 채팅 페이지
│   ├── 2_🤖_Models.py     # 모델 관리 페이지
│   └── 3_⚙️_Settings.py   # 설정 페이지
├── utils/
│   └── ollama_client.py    # Ollama API 클라이언트
├── requirements.txt        # Python 의존성
└── README.md              # 프로젝트 문서
```

## 📖 사용 가이드

### 홈 페이지
- Ollama 서버 연결 상태 확인
- 설치된 모델 목록 확인
- 빠른 네비게이션

### 채팅 페이지
1. 사이드바에서 사용할 모델 선택
2. 하단 입력창에 메시지 입력
3. AI의 응답을 실시간으로 확인
4. 대화 내역 삭제 또는 내보내기

### 모델 관리 페이지
- **설치된 모델**: 현재 설치된 모델 목록 확인 및 삭제
- **모델 다운로드**:
  - 직접 모델 이름 입력하여 다운로드
  - 인기 모델 빠른 다운로드 버튼 사용

### 설정 페이지
- **서버 설정**: Ollama 서버 주소 변경
- **앱 설정**: 채팅 및 모델 동작 설정
- **정보**: 버전 정보 및 유용한 링크

## 🎨 인기 모델

| 모델 | 설명 | 크기 |
|------|------|------|
| `llama3.2` | Meta의 최신 Llama 모델 | ~2GB |
| `llama3.2:1b` | 경량화된 버전 | ~1.3GB |
| `mistral` | Mistral AI의 7B 모델 | ~4.1GB |
| `phi3` | Microsoft의 경량 모델 | ~2.3GB |
| `gemma2:2b` | Google의 Gemma 2 | ~1.6GB |
| `qwen2.5:0.5b` | Alibaba의 초경량 모델 | ~397MB |
| `codellama` | 코딩 특화 모델 | ~3.8GB |

더 많은 모델은 [Ollama 라이브러리](https://ollama.ai/library)에서 확인하세요.

## ⚙️ 환경 설정

기본적으로 앱은 `http://localhost:11434`에서 실행되는 Ollama 서버에 연결합니다.

다른 호스트를 사용하려면:
1. Settings 페이지로 이동
2. 서버 주소 입력
3. 저장 후 연결 테스트

## 🔧 문제 해결

### Ollama 서버에 연결할 수 없습니다
- Ollama가 설치되어 있는지 확인: `ollama --version`
- Ollama 서비스가 실행 중인지 확인: `ollama serve`
- 방화벽 설정 확인

### 모델이 없습니다
- Models 페이지에서 모델 다운로드
- 또는 터미널에서: `ollama pull llama3.2`

### 스트리밍이 느립니다
- 더 작은 모델 사용 (예: `llama3.2:1b`, `qwen2.5:0.5b`)
- 시스템 리소스 확인 (CPU, RAM)

## 🛠️ 기술 스택

- **Frontend**: Streamlit 1.51
- **Backend**: Ollama Python Library 0.3.1
- **AI Models**: Ollama

## 📝 라이선스

MIT License

## 🙏 기여

이슈와 풀 리퀘스트를 환영합니다!

## 🔗 유용한 링크

- [Ollama 공식 웹사이트](https://ollama.ai)
- [Ollama GitHub](https://github.com/ollama/ollama)
- [Ollama 모델 라이브러리](https://ollama.ai/library)
- [Streamlit 문서](https://docs.streamlit.io)

---

Made with ❤️ using Streamlit and Ollama
