"""Ollama API client utility module"""
import ollama
from typing import List, Dict, Generator
import streamlit as st


def get_ollama_host() -> str:
    """Get Ollama host from session state or default"""
    return st.session_state.get("ollama_host", "http://localhost:11434")


def check_ollama_connection() -> bool:
    """Check if Ollama server is accessible"""
    try:
        client = ollama.Client(host=get_ollama_host())
        client.list()
        return True
    except Exception as e:
        st.error(f"Ollama 서버에 연결할 수 없습니다: {str(e)}")
        return False


def get_available_models() -> List[Dict]:
    """Get list of available models from Ollama"""
    try:
        client = ollama.Client(host=get_ollama_host())
        response = client.list()
        return response.get('models', [])
    except Exception as e:
        st.error(f"모델 목록을 가져올 수 없습니다: {str(e)}")
        return []


def chat_stream(model: str, messages: List[Dict[str, str]]) -> Generator:
    """Stream chat responses from Ollama"""
    try:
        client = ollama.Client(host=get_ollama_host())
        stream = client.chat(
            model=model,
            messages=messages,
            stream=True
        )
        for chunk in stream:
            if 'message' in chunk:
                yield chunk['message']['content']
    except Exception as e:
        yield f"\n\n오류가 발생했습니다: {str(e)}"


def chat(model: str, messages: List[Dict[str, str]]) -> str:
    """Get chat response from Ollama (non-streaming)"""
    try:
        client = ollama.Client(host=get_ollama_host())
        response = client.chat(
            model=model,
            messages=messages
        )
        return response['message']['content']
    except Exception as e:
        return f"오류가 발생했습니다: {str(e)}"


def pull_model(model_name: str) -> Generator:
    """Pull a model from Ollama library"""
    try:
        client = ollama.Client(host=get_ollama_host())
        current_digest = ''
        for progress in client.pull(model_name, stream=True):
            digest = progress.get('digest', '')
            if digest != current_digest and digest:
                current_digest = digest

            status = progress.get('status', '')
            total = progress.get('total', 0)
            completed = progress.get('completed', 0)

            if total > 0:
                percent = (completed / total) * 100
                yield f"{status}: {percent:.1f}%"
            else:
                yield status
    except Exception as e:
        yield f"모델 다운로드 중 오류 발생: {str(e)}"


def delete_model(model_name: str) -> bool:
    """Delete a model from Ollama"""
    try:
        client = ollama.Client(host=get_ollama_host())
        client.delete(model_name)
        return True
    except Exception as e:
        st.error(f"모델 삭제 중 오류 발생: {str(e)}")
        return False


def get_model_info(model_name: str) -> Dict:
    """Get detailed information about a model"""
    try:
        client = ollama.Client(host=get_ollama_host())
        return client.show(model_name)
    except Exception as e:
        st.error(f"모델 정보를 가져올 수 없습니다: {str(e)}")
        return {}
