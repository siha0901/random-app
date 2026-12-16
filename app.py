import streamlit as st
import pandas as pd

st.title("🩹 내 상처에 딱 맞는 밴드 추천기")
st.write("상처 상태를 선택하고 슬라이더를 조절해서 딱 맞는 밴드를 찾아보세요!")

wound = st.selectbox(
    "상처 종류 선택",
    ["넘어져서 까짐", "칼에 살짝 베임", "뜨거운 것에 데임", "여드름/작은 뾰루지"]
)

ooze = st.slider("진물(물집) 정도 (1: 거의 없음 ~ 5: 아주 많음)", 1, 5, 2)
water = st.slider("물에 닿는 정도 (1: 안 닿음 ~ 5: 자주 닿음)", 1, 5, 3)
count = st.slider("일주일 동안 필요한 개수 (개)", 1, 10, 5)

if st.button("🩹 밴드 추천받기"):
    st.subheader("📋 상처 분석 및 밴드 추천 결과")

    # 조건에 따라 추천 밴드 결정 (화공 + 간호 + 경영 내용)
    if ooze >= 4 or wound == "뜨거운 것에 데임":
        band = "진물 흡수 젤 밴드 (습윤 밴드)"
        chem = "말랑한 젤 성분이 진물을 빨아들여 흉터를 줄여줘요."
        nurse = "하얗게 부풀어 오르면 떼고 새 밴드로 갈아주세요."
        price = 1200 * count
        tip = "진물이 많을 때는 연고를 바르지 말고 이 밴드만 붙이는 게 좋아요!"
        score = 96
    elif water >= 4:
        band = "완전 방수 밴드"
        chem = "얇은 비닐 막이 물과 세균이 들어오는 걸 막아줘요."
        nurse = "샤워 후 물기가 들어갔다면 바로 새 밴드로 교체하세요."
        price = 500 * count
        tip = "손을 자주 씻거나 샤워할 때 아주 유용해요!"
        score = 92
    elif wound == "여드름/작은 뾰루지":
        band = "티 안 나는 투명 패치"
        chem = "아주 얇고 투명한 막으로 상처를 보호하고 진물을 흡수해요."
        nurse = "손으로 짜지 말고 깨끗이 씻은 뒤 바로 붙여주세요."
        price = 300 * count
        tip = "얼굴에 붙여도 티가 거의 나지 않아 외출할 때 좋아요!"
        score = 95
    else:
        band = "기본 천(일반) 밴드"
        chem = "바람이 잘 통하는 천 재질이라 가벼운 상처에 좋아요."
        nurse = "흐르는 물에 씻고 연고를 바른 뒤 하루 한 번 갈아주세요."
        price = 200 * count
        tip = "가벼운 상처는 가성비 좋은 일반 밴드로 충분해요!"
        score = 90

    # 큰 점수 보여주기 (예시의 '78점' 부분)
    st.metric(label="추천 적합도", value=f"{score}점", delta="아주 잘 맞음")

    # ANI학과 캐릭터 그림 넣는 자리 (실제 이미지 파일이 있으면 아래 #을 지우세요)
    # st.image("band_character.png", width=250)

    # 표로 깔끔하게 정리하기 (예시의 표 부분)
    result_table = pd.DataFrame({
        "항목": ["상처 종류", "추천 밴드", "재료 특징 (화공)", "관리 방법 (간호)", "일주일 예상 비용 (경영)"],
        "결과": [wound, band, chem, nurse, f"약 {price:,}원"]
    })
    st.table(result_table)

    # 맨 아래 한 줄 요약 박스
    st.success(tip)
