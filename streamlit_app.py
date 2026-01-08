import streamlit as st
import pandas as pd
import numpy as np
from datetime import date, time, datetime

# 앱 타이틀
st.title("🎈 Streamlit 요소 데모 — 한 페이지 예제")

# 간단한 설명 (마크다운 사용 예시)
st.markdown(
    """
    이 페이지는 Streamlit에서 단일 페이지에 넣을 수 있는 주요 요소들의 예시를 모아둔 **학습용 데모**입니다.
    각 요소 위에는 한국어로 사용법을 설명하는 주석(각주)이 달려 있습니다.
    """
)

################################################################################
# 텍스트와 미디어
################################################################################

st.header("텍스트 및 표시")

# 기본 텍스트 출력: 문자열 또는 변수 출력에 사용
st.write("`st.write`는 가장 범용적인 출력 함수입니다.")

# 텍스트, 코드, 라텍스 등 다양한 포맷
st.text("일반 텍스트: st.text()")
st.code("print('Hello Streamlit')")  # 각주: 코드 블록 출력
st.latex("E = mc^2")  # 각주: 라텍스 수식 출력

# 이미지, 오디오, 비디오 예시 (로컬/URL 가능) - 예시로 Streamlit의 아이콘 사용
st.image("https://static.streamlit.io/examples/dice.jpg", caption="예시 이미지")
# 오디오/비디오는 사용 환경에 따라 재생되지 않을 수 있음
st.audio("https://www2.cs.uic.edu/~i101/SoundFiles/StarWars60.wav")

################################################################################
# 레이아웃: 컬럼, 확장패널, 탭, 사이드바
################################################################################

st.header("레이아웃 및 컨테이너")

col1, col2 = st.columns(2)
with col1:
    st.subheader("왼쪽 컬럼")
    st.write("컬럼 내부에 위젯을 배치할 수 있습니다.")
with col2:
    st.subheader("오른쪽 컬럼")
    st.write("레이아웃을 사용해 반응형 구성을 만들 수 있습니다.")

with st.expander("확장 패널 (expander)"):
    st.write("이곳에 숨기거나 접을 수 있는 설명을 넣습니다.")

tab1, tab2 = st.tabs(["탭 A", "탭 B"])
with tab1:
    st.write("탭 A 내용")
with tab2:
    st.write("탭 B 내용")

st.sidebar.header("사이드바 예시")
st.sidebar.write("사이드바에 설정을 넣어 앱의 동작을 조정할 수 있습니다.")

################################################################################
# 상호작용 위젯: 버튼, 체크박스, 라디오, 셀렉트박스, 슬라이더, 입력
################################################################################

st.header("상호작용 위젯 (Inputs)")

if st.button("버튼 클릭 (st.button)"):
    st.write("버튼이 클릭되었습니다!")  # 각주: 버튼 클릭 시 동작 처리

agree = st.checkbox("이용약관에 동의합니다 (st.checkbox)")
st.write("동의 여부:", agree)

gender = st.radio("성별 선택 (st.radio)", ("남성", "여성", "기타"))
st.write("선택된 성별:", gender)

option = st.selectbox("옵션 선택 (st.selectbox)", ["옵션 1", "옵션 2", "옵션 3"])
st.write("선택된 옵션:", option)

multi = st.multiselect("다중 선택 (st.multiselect)", ["A", "B", "C"], default=["A"])
st.write("선택된 항목들:", multi)

age = st.slider("나이 (st.slider)", 0, 120, 25)
st.write("나이:", age)

number = st.number_input("숫자 입력 (st.number_input)", min_value=0, max_value=100, value=10)
st.write("입력한 숫자:", number)

text = st.text_input("한 줄 텍스트 입력 (st.text_input)", "안녕하세요")
st.write("입력 텍스트:", text)

textarea = st.text_area("여러 줄 텍스트 (st.text_area)", "여기에 메모를 남겨보세요.")
st.write("텍스트 길이:", len(textarea))

selected_date = st.date_input("날짜 입력 (st.date_input)", date.today())
st.write("선택한 날짜:", selected_date)

selected_time = st.time_input("시간 입력 (st.time_input)", time(12, 0))
st.write("선택한 시간:", selected_time)

uploaded_file = st.file_uploader("파일 업로드 (st.file_uploader)")
if uploaded_file is not None:
    st.write("업로드된 파일명:", uploaded_file.name)

color = st.color_picker('색 선택 (st.color_picker)', '#00f900')
st.write('선택한 색:', color)

################################################################################
# 폼 (Form) 예시: 여러 입력을 모아 한번에 제출
################################################################################

with st.form("my_form"):
    st.write("폼 예시: 이름과 숫자를 입력 후 제출")
    name = st.text_input("이름")
    qty = st.number_input("수량", min_value=1, max_value=10, value=1)
    submitted = st.form_submit_button("제출")
    if submitted:
        st.success(f"{name}님, {qty}개 접수되었습니다.")

################################################################################
# 상태 관리: session_state 사용 예시
################################################################################

st.header("상태 관리 (session_state)")

if 'count' not in st.session_state:
    st.session_state.count = 0

def incr():
    st.session_state.count += 1

st.button('증가', on_click=incr)
st.write('카운터:', st.session_state.count)

################################################################################
# 진행 표시기, 스피너, 메트릭
################################################################################

st.header("피드백: 진행표시기, 스피너, 메트릭")

import time

if st.button('진행 표시 예시'):
    with st.spinner('처리중...'):
        time.sleep(0.5)
    st.success('처리 완료')

st.metric(label="온도", value="21°C", delta="+1.2°C")

################################################################################
# 데이터 표시: 표, 데이터프레임, 차트, 지도
################################################################################

st.header("데이터 표시 및 차트")

# 샘플 데이터 생성
df = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)

st.write("데이터프레임 예시 (st.dataframe)")
st.dataframe(df)

st.write("정적 테이블 (st.table)")
st.table(df.head())

st.line_chart(df[['a', 'b']])
st.area_chart(df[['a', 'c']])
st.bar_chart(df['b'])

# 맵: 위도/경도 컬럼이 있는 경우 간단히 시각화 가능
map_df = pd.DataFrame(
    np.random.randn(100, 2) / [50, 50] + [37.56, 126.97],
    columns=['lat', 'lon']
)
st.map(map_df)

################################################################################
# 고급: Plotly / Altair 예시 (설치되어 있으면 동작)
################################################################################

st.header("고급 차트 예시 (Altair)")
import altair as alt

chart = alt.Chart(df.reset_index()).mark_line().encode(x='index', y='a')
st.altair_chart(chart, use_container_width=True)

################################################################################
# 캐싱 예시
################################################################################

st.header("캐싱 (성능 최적화)")

@st.cache_data
def expensive_calc(x):
    time.sleep(0.5)
    return x * 2

val = expensive_calc(10)
st.write('캐시 결과 예시:', val)

################################################################################
# 마무리 안내
################################################################################

st.info('이 페이지는 Streamlit의 주요 위젯과 레이아웃을 한 곳에 모은 학습용 예제입니다.')
st.write('더 보고 싶은 예시가 있으면 알려주세요 — 코드를 확장해 드립니다.')

# 각주: 개발자는 이 파일을 수정하여 위젯 사용법을 직접 실험해보세요.
