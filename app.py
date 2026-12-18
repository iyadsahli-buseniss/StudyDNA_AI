import streamlit as st
st.title("StudyDNA AI")
col1, col2 = st.columns(2)
with col1:
    st.header("student name")
    name = st.text_input("enter your name ")
with col2:
    st.header("student score")
    score = st.number_input("enter your score",
                            max_value=20,
                            min_value=0
)
subject = st.selectbox("select your fav subject",
                       ["Mathematics", "Physics", "Chymestry", "engineer science"]
)
st.info(f"your select is {subject}")

if st.button("check performance"):
    if score >= 15:
        st.success(f"Excellent {name}")
    elif score >= 10:
        st.warning(f"u passed but not okay {name}")
    else:
        st.error(f"u should improve yourself {name}")