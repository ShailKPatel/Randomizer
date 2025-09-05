import streamlit as st
import random
import datetime

st.set_page_config(page_title="Randomizer", layout="wide")

st.title("🎲 Randomizer App")
st.write("Summon randomness at will — numbers, dates, choices, colors, dice, and more.")

# --- Random Number Generator ---
st.subheader("Random Number")
col1, col2 = st.columns(2)
with col1:
    min_val = st.number_input("Minimum", value=1)
with col2:
    max_val = st.number_input("Maximum", value=100)

if st.button("Generate Random Number"):
    if min_val <= max_val:
        st.success(f"🎯 Your random number: **{random.randint(int(min_val), int(max_val))}**")
    else:
        st.error("Minimum must be less than or equal to Maximum.")

# --- Random Date Generator ---
st.subheader("Random Date")
start_date = st.date_input("Start Date", datetime.date(2000, 1, 1))
end_date = st.date_input("End Date", datetime.date.today())
if st.button("Generate Random Date"):
    if start_date <= end_date:
        delta = (end_date - start_date).days
        random_days = random.randint(0, delta)
        random_date = start_date + datetime.timedelta(days=random_days)
        st.success(f"📅 Your random date: **{random_date}**")
    else:
        st.error("Start Date must be before End Date.")

# --- Random Choice from List ---
st.subheader("Random Choice")
items = st.text_area("Enter items (one per line)")
if st.button("Pick Random Item"):
    options = [item.strip() for item in items.splitlines() if item.strip()]
    if options:
        st.success(f"🌀 Chosen item: **{random.choice(options)}**")
    else:
        st.warning("Please enter at least one item.")

# --- Random Password Generator ---
st.subheader("Random Password")
length = st.slider("Password Length", min_value=4, max_value=32, value=12)
if st.button("Generate Random Password"):
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()?"
    password = "".join(random.choice(chars) for _ in range(length))
    st.success(f"🔑 Your random password: **{password}**")

# --- Dice Roller ---
st.subheader("Dice Roller")
num_dice = st.slider("Number of Dice", 1, 10, 2)
sides = st.selectbox("Number of Sides", [4, 6, 8, 10, 12, 20])
if st.button("Roll Dice"):
    rolls = [random.randint(1, sides) for _ in range(num_dice)]
    st.success(f"🎲 Rolls: {', '.join(map(str, rolls))}")

# --- Random Color ---
st.subheader("Random Color")
if st.button("Generate Random Color"):
    color = "#{:06x}".format(random.randint(0, 0xFFFFFF))
    st.success(f"🎨 Your random color: **{color}**")
    st.markdown(f"<div style='width:100px;height:50px;background-color:{color};border-radius:8px;'></div>", unsafe_allow_html=True)

# --- Random Emoji ---
st.subheader("Random Emoji")
emoji_list = ["😀", "😂", "😎", "🤯", "🔥", "🚀", "🍕", "🐉", "🌌", "🎧", "📚", "💡"]
if st.button("Generate Random Emoji"):
    st.success(f"😀 Your emoji: **{random.choice(emoji_list)}**")

# --- Random Coordinates ---
st.subheader("Random Coordinates")
if st.button("Generate Random Location"):
    lat = round(random.uniform(-90, 90), 6)
    lon = round(random.uniform(-180, 180), 6)
    st.success(f"📍 Latitude: {lat}, Longitude: {lon}")

# --- Random Quote ---
st.subheader("Random Quote")
quotes = [
    "Not all those who wander are lost. – J.R.R. Tolkien",
    "Stay hungry, stay foolish. – Steve Jobs",
    "In the middle of difficulty lies opportunity. – Albert Einstein",
    "The best way to predict the future is to invent it. – Alan Kay",
    "What we think, we become. – Buddha"
]
if st.button("Generate Random Quote"):
    st.success(f"📝 {random.choice(quotes)}")
