import streamlit as st


# Function to initialize or reset the game state
def reset_game():
    st.session_state.low = st.session_state.min_range
    st.session_state.high = st.session_state.max_range
    st.session_state.attempts = 0
    st.session_state.guessed = False


st.set_page_config(page_title="AI Number Guesser", page_icon="🤖")

# --- SIDEBAR SETTINGS ---
st.sidebar.header("Game Settings")
min_val = st.sidebar.number_input("Minimum Value", value=1)
max_val = st.sidebar.number_input("Maximum Value", value=100)

# Store ranges in session state so they don't change mid-game
if 'min_range' not in st.session_state or st.sidebar.button("Update Range & Restart"):
    st.session_state.min_range = min_val
    st.session_state.max_range = max_val
    reset_game()

# --- MAIN INTERFACE ---
st.title("🤖 AI Number Guesser")
st.write(f"Think of a number between **{st.session_state.min_range}** and **{st.session_state.max_range}**.")

if not st.session_state.guessed:
    # Logic: Binary Search Midpoint
    current_guess = (st.session_state.low + st.session_state.high) // 2

    st.subheader(f"My Guess: {current_guess}")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("Higher 🔼"):
            st.session_state.low = current_guess + 1
            st.session_state.attempts += 1
            st.rerun()

    with col2:
        if st.button("Correct! ✅"):
            st.session_state.guessed = True
            st.session_state.attempts += 1
            st.rerun()

    with col3:
        if st.button("Lower 🔽"):
            st.session_state.high = current_guess - 1
            st.session_state.attempts += 1
            st.rerun()

    st.divider()
    st.info(f"Current Attempt Count: {st.session_state.attempts}")

else:
    st.success(f"🎉 Got it! The number was {(st.session_state.low + st.session_state.high) // 2}.")
    st.balloons()
    if st.button("Play Again"):
        reset_game()
        st.rerun()
