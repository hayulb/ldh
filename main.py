import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="이도헌 프로필", page_icon="😎", layout="centered")

# 2. 타이틀
st.title("😎 이도헌의 프로필")
st.markdown("---")

# 3. 기본 정보 (프로필 카드 형태)
st.markdown("### 📝 인적 사항")
st.info("**👋 이름:** 이도헌")
st.info("**🎒 직업:** 학생")

st.markdown("---")

# 4. 취향 분석 (좌우 배치)
st.markdown("### 📊 취향 분석")
left_col, right_col = st.columns(2)

with left_col:
    st.success("#### 🎉 좋아하는 것\n- **놀기** (노는 게 제일 좋아!)")

with right_col:
    st.error("#### 🤫 싫어하는 것\n- **박하율** (조심하세요 ❌)")

# 5. 푸터
st.markdown("---")
st.caption("© 2026 이도헌 프로필 페이지. Powered by Streamlit.")
