import streamlit as st

st.set_page_config(
    page_title="SafeRoad",
    page_icon="🚦"
)

st.title("🚦 SafeRoad")
st.subheader("Smart Road Safety Assistant")

menu = st.sidebar.selectbox(
    "Choose Section",
    ["Home", "Traffic Rules", "Road Signs",
     "Safety Tips", "Emergency Help", "Quiz"]
)

if menu == "Home":
    st.success("Welcome to SafeRoad!")
    st.write("Your guide to safer roads.")

elif menu == "Traffic Rules":
    st.header("🚦 Traffic Rules")
    st.write("1. Always wear a helmet.")
    st.write("2. Wear a seat belt.")
    st.write("3. Follow traffic signals.")
    st.write("4. Never use a phone while driving.")

elif menu == "Road Signs":
    st.header("🚧 Road Signs")
    st.write("🛑 Stop")
    st.write("🚸 Pedestrian Crossing")
    st.write("⚠️ Warning")

elif menu == "Safety Tips":
    st.header("🛡️ Safety Tips")
    st.write("Always follow traffic rules.")
    st.write("Use pedestrian crossings.")
    st.write("Stay alert on roads.")

elif menu == "Emergency Help":
    st.header("🚑 Emergency Help")
    st.write("India Emergency Number: 112")

elif menu == "Quiz":
    st.header("📝 Road Safety Quiz")

    answer = st.radio(
        "What should you wear while riding a two-wheeler?",
        ["Helmet", "Cap", "Headphones"]
    )

    if st.button("Submit Answer"):
        if answer == "Helmet":
            st.success("Correct Answer!")
        else:
            st.error("Wrong Answer. Try Again!")
