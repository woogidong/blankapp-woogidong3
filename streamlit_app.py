import streamlit as st
import matplotlib.pyplot as plt
from io import BytesIO
import difflib

st.title("📘 수학 개념 사전 (초·중·고)")
grade = st.radio("학년 수준을 선택하세요", ("초등학교", "중학교", "고등학교", "전체"), horizontal=True)

# 간단한 데이터베이스 예시 (추가/수정 가능)
MATH_DICT = {
    "분수": {
        "levels": ["초등학교", "중학교"],
        "definition": "전체를 같은 크기의 여러 부분으로 나누고 그 중 일부를 표시한 수. 예: 1/2, 3/4",
        "examples": ["1/2는 전체를 둘로 나눈 것 중 하나", "3/4는 전체를 네 부분으로 나눈 것 중 세 부분"],
        "exercise": {
            "problem": "피자를 8등분 중 3조각을 먹었습니다. 먹은 양을 분수로 쓰세요.",
            "solution": "3/8"
        },
        "visual": "fraction_pie"
    },
    "정수": {
        "levels": ["초등학교", "중학교"],
        "definition": "소수나 분수가 아닌 ... 음수, 0, 양수의 집합.",
        "examples": ["-3, -1, 0, 2, 10"],
        "exercise": {
            "problem": "다음 중 정수가 아닌 것은? 3, 0, -2, 1/2",
            "solution": "1/2"
        },
        "visual": "number_line"
    },
    "피타고라스의 정리": {
        "levels": ["중학교", "고등학교"],
        "definition": "직각삼각형에서 빗변의 제곱은 다른 두 변의 제곱의 합과 같다: c^2 = a^2 + b^2",
        "examples": ["한 변이 3, 다른 변이 4인 직각삼각형의 빗변은 5"],
        "exercise": {
            "problem": "직각삼각형에서 두 변이 5와 12일 때 빗변의 길이는?",
            "solution": "13 (왜냐하면 5^2 + 12^2 = 25 + 144 = 169, sqrt(169)=13)"
        },
        "visual": "right_triangle"
    },
    "함수": {
        "levels": ["중학교", "고등학교"],
        "definition": "각 입력에 대해 하나의 출력이 정해지는 대응 관계.",
        "examples": ["y = 2x + 1 (일차함수)", "y = x^2 (이차함수)"],
        "exercise": {
            "problem": "함수 y = 2x + 1에서 x=3일 때 y는?",
            "solution": "y = 7"
        },
        "visual": "quadratic"
    },
    "도형의 넓이(사각형)": {
        "levels": ["초등학교"],
        "definition": "사각형의 넓이는 가로 × 세로",
        "examples": ["가로 5, 세로 3이면 넓이는 15"],
        "exercise": {
            "problem": "가로가 7cm, 세로가 4cm인 직사각형의 넓이는?",
            "solution": "28 cm^2"
        },
        "visual": "shape_area"
    },
    "평균(산술평균)": {
        "levels": ["중학교", "고등학교"],
        "definition": "값들을 모두 더한 후 개수로 나눈 값.",
        "examples": ["숫자 2,3,7의 평균은 (2+3+7)/3 = 4"],
        "exercise": {
            "problem": "숫자 4, 6, 10의 평균은?",
            "solution": "20/3 ≒ 6.666..."
        },
        "visual": "bar_chart"
    },
}

def filter_terms_by_level(level):
    if level == "전체":
        return sorted(MATH_DICT.keys())
    return sorted([k for k, v in MATH_DICT.items() if level in v["levels"]])

ALL_TERMS = filter_terms_by_level(grade)

st.write("찾을 용어를 입력하거나 목록에서 선택하세요.")
term_input = st.text_input("검색어", "")
suggestions = [t for t in ALL_TERMS if term_input.strip().lower() in t.lower()] if term_input else ALL_TERMS
selected = st.selectbox("제안된 항목", ["(검색어를 입력하세요)"] + suggestions)

search_button = st.button("검색")

def show_not_found(query):
    st.warning(f"'{query}'(을)를 찾을 수 없습니다.")
    close = difflib.get_close_matches(query, ALL_TERMS, n=5, cutoff=0.4)
    if close:
        st.info("유사한 항목:")
        for c in close:
            st.write("- " + c)
    st.write("데이터베이스에 없는 용어는 앞으로 추가할 수 있습니다.")

@st.cache_data
def plot_fraction_pie(numer, denom):
    fig, ax = plt.subplots(figsize=(3,3))
    sizes = [numer, denom - numer]
    labels = [f"{numer}/{denom}", ""]
    ax.pie(sizes, labels=labels, startangle=90, colors=["#4CAF50", "#E0E0E0"])
    ax.axis('equal')
    buf = BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format="png", dpi=120)
    plt.close(fig)
    buf.seek(0)
    return buf

@st.cache_data
def plot_number_line(value=None):
    fig, ax = plt.subplots(figsize=(6,1.5))
    ax.hlines(0, -10, 10)
    ax.set_ylim(-1,1)
    ax.set_yticks([])
    ax.set_xticks(range(-10,11))
    ax.set_xlim(-10,10)
    if value is not None:
        ax.plot(value, 0, 'ro')
        ax.annotate(str(value), (value,0.1), ha='center')
    plt.tight_layout()
    buf = BytesIO()
    plt.savefig(buf, format="png", dpi=120)
    plt.close(fig)
    buf.seek(0)
    return buf

@st.cache_data
def plot_right_triangle(a=3, b=4):
    c = (a**2 + b**2)**0.5
    fig, ax = plt.subplots(figsize=(4,3))
    ax.plot([0, a, 0], [0, 0, b], '-k')
    ax.fill([0, a, 0], [0, 0, b], alpha=0.2)
    ax.text(a/2, -0.1, f"a={a}", ha='center')
    ax.text(-0.1, b/2, f"b={b}", va='center', rotation=90)
    ax.text(a/2, b/2, f"c={c:.2f}")
    ax.set_aspect('equal')
    ax.axis('off')
    buf = BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format="png", dpi=120)
    plt.close(fig)
    buf.seek(0)
    return buf

@st.cache_data
def plot_quadratic():
    import numpy as np
    x = np.linspace(-5,5,400)
    y = x**2
    fig, ax = plt.subplots(figsize=(5,3))
    ax.plot(x,y)
    ax.axhline(0, color='black', linewidth=0.5)
    ax.axvline(0, color='black', linewidth=0.5)
    ax.set_title("y = x^2")
    buf = BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format="png", dpi=120)
    plt.close(fig)
    buf.seek(0)
    return buf

@st.cache_data
def plot_shape_area(width=5, height=3):
    fig, ax = plt.subplots(figsize=(4,3))
    rect = plt.Rectangle((0,0), width, height, fill=True, color="#90CAF9")
    ax.add_patch(rect)
    ax.set_xlim(0, max(width+1,6))
    ax.set_ylim(0, max(height+1,4))
    ax.set_aspect('equal')
    ax.text(width/2, height/2, f"{width} × {height} = {width*height}", ha='center', va='center', weight='bold')
    ax.axis('off')
    buf = BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format="png", dpi=120)
    plt.close(fig)
    buf.seek(0)
    return buf

@st.cache_data
def plot_bar_chart(values=[2,3,5], labels=["A","B","C"]):
    fig, ax = plt.subplots(figsize=(4,3))
    ax.bar(labels, values, color="#FFB74D")
    ax.set_title("간단한 막대그래프")
    buf = BytesIO()
    plt.tight_layout()
    plt.savefig(buf, format="png", dpi=120)
    plt.close(fig)
    buf.seek(0)
    return buf

def display_term(term):
    info = MATH_DICT[term]
    st.header(term)
    st.markdown("**정의**")
    st.write(info["definition"])
    st.markdown("**예시**")
    for ex in info["examples"]:
        st.write("- " + ex)
    st.markdown("**간단한 예제**")
    st.write(info["exercise"]["problem"])
    with st.expander("정답 보기"):
        st.success(info["exercise"]["solution"])
    st.markdown("**시각적 자료**")
    vt = info.get("visual")
    if vt == "fraction_pie":
        # 기본 분수 예시: 3/8
        buf = plot_fraction_pie(3, 8)
        st.image(buf)
    elif vt == "number_line":
        buf = plot_number_line(2)
        st.image(buf)
    elif vt == "right_triangle":
        buf = plot_right_triangle(3,4)
        st.image(buf)
    elif vt == "quadratic":
        buf = plot_quadratic()
        st.image(buf)
    elif vt == "shape_area":
        buf = plot_shape_area(7,4)
        st.image(buf)
    elif vt == "bar_chart":
        buf = plot_bar_chart()
        st.image(buf)
    else:
        st.info("시각적 자료가 준비되어 있지 않습니다. 필요하면 추가해주세요.")

# 동작: 선택 또는 입력 후 검색 버튼
if search_button:
    query = term_input.strip() or (selected if selected != "(검색어를 입력하세요)" else "")
    if not query:
        st.warning("검색어를 입력하거나 목록에서 항목을 선택하세요.")
    else:
        # 정확히 일치하는 항목 찾기 (대소문자 무시)
        key = None
        for k in MATH_DICT:
            if k.lower() == query.lower():
                key = k
                break
        if key:
            display_term(key)
        else:
            # 대치 가능한 항목들 제시
            matches = difflib.get_close_matches(query, MATH_DICT.keys(), n=5, cutoff=0.4)
            if matches:
                st.info("유사한 항목 중 선택하세요:")
                pick = st.selectbox("유사 항목", ["선택하세요"] + matches)
                if pick != "선택하세요":
                    display_term(pick)
            else:
                show_not_found(query)

st.write("---")
st.caption("이 사전은 예시 데이터로 구성되어 있습니다. 항목을 추가하거나 내용을 확장하려면 streamlit_app.py의 MATH_DICT를 수정하세요.")
