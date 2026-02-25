import streamlit as st
import requests
import os
from dotenv import load_dotenv
import urllib.parse

# 1️⃣ .env에서 JWT 키 불러오기
load_dotenv()
JWT_KEY = os.getenv("LOSTARK_JWT_KEY")

st.title("🔹 로스트아크 캐릭터 조회")

# 2️⃣ JWT 로드 확인
if JWT_KEY is None:
    st.error("❌ JWT 키가 로드되지 않았습니다. .env 파일 확인 필요")
else:
    st.success("✅ JWT 키 로드 완료")

nickname = st.text_input("검색할 캐릭터 닉네임 입력 (한글/영문 가능)")

if st.button("검색"):
    if not nickname:
        st.warning("닉네임을 입력해주세요.")
    else:
        st.info("API 호출 중...")

        # 3️⃣ 한글/특수문자 닉네임 URL 인코딩
        nickname_encoded = urllib.parse.quote(nickname)

        # 4️⃣ 캐릭터 프로필 API URL
        url = f"https://developer-lostark.game.onstove.com/armories/characters/{nickname_encoded}/profiles"

        # 5️⃣ JWT 인증 헤더
        headers = {
            "Authorization": f"bearer {JWT_KEY}",
            "Accept": "application/json"
        }

        try:
            # 6️⃣ API 호출
            res = requests.get(url, headers=headers)

            if res.status_code == 200:
                data = res.json()
                st.success("✅ 호출 성공!")
                st.subheader("캐릭터 기본 정보")
                st.write(f"닉네임: {data.get('CharacterName')}")
                st.write(f"서버: {data.get('ServerName')}")
                st.write(f"레벨: {data.get('CharacterLevel')}")
                st.write(f"클래스: {data.get('CharacterClassName')}")
                st.write(f"아이템 레벨: {data.get('ItemMaxLevel')}")
            elif res.status_code == 401:
                st.error("❌ 401 Unauthorized: JWT 키 문제")
            elif res.status_code == 403:
                st.error("❌ 403 Forbidden: API 승인 범위 확인 필요")
            elif res.status_code == 404:
                st.error("❌ 404 Not Found: 캐릭터가 존재하지 않음")
            else:
                st.error(f"⚠️ 기타 오류: {res.status_code}")

        except Exception as e:
            st.error(f"오류 발생: {e}")