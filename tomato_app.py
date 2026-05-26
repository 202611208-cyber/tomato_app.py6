import streamlit as st
import numpy as np
import pandas as pd
import joblib
import os

# 페이지 설정
st.set_page_config(page_title="방울토마토 착과율 예측", page_icon="🍅", layout="centered")

st.title("🍅 스마트팜 방울토마토 착과율 예측 시스템")
st.write("온실 내부 환경 정보를 입력하면 예상 착과율을 실시간으로 예측합니다.")

# 모델 파일 로드
model_path = "tomato_model.pkl"

if not os.path.exists(model_path):
    st.error(f"❌ '{model_path}' 파일이 서버에 업로드되지 않았거나 찾을 수 없습니다.")
else:
    try:
        model = joblib.load(model_path)
        
        # 사이드바 입력창
        st.sidebar.header("환경 변수 제어판")
        temp = st.sidebar.slider("내부 온도 (°C)", 10.0, 35.0, 22.5, step=0.1)
        humidity = st.sidebar.slider("내부 습도 (%)", 40.0, 100.0, 70.0, step=0.1)
        soil_temp = st.sidebar.slider("지온 (°C)", 10.0, 30.0, 20.0, step=0.1)

        # 예측 버튼 및 결과 출력
        if st.button("착과율 예측하기"):
            # 데이터프레임 변환 (모델 학습 컬럼명 매칭 필수)
            input_data = pd.DataFrame([[temp, humidity, soil_temp]], columns=['내부온도', '내부습도', '지온'])
            prediction = model.predict(input_data)[0]

            st.success(f"📊 예측된 방울토마토 착과율은 **{prediction:.2f}%** 입니다.")
    except Exception as e:
        st.error(f"💥 모델 로딩 또는 예측 중 오류 발생: {e}")