import streamlit as st
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.title("AI API 실습")

# --- 대화 기록 초기화 (2~3줄 추가) ---
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

question = st.text_input("AI에게 질문하세요")

if st.button("질문 보내기"):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=question
    )
    st.write("### AI 응답")
    st.write(response.text)

    # --- 대화 기록 저장 (추가) ---
    st.session_state.chat_history.append(f"Q: {question} → A: {response.text}")

# --- 대화 기록 출력 (추가) ---
if st.session_state.chat_history:
    st.write("### 대화 기록")
    for chat in st.session_state.chat_history:
        st.write(chat)