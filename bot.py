import streamlit as st

# Predefined rules for chatbot responses
def get_bot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I assist you today?"
    elif "your name" in user_input:
        return "I am a simple rule-based chatbot built in Python!"
    elif "how are you" in user_input:
        return "I'm just a bunch of code, but I'm functioning perfectly!"
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day!"
    elif "weather" in user_input:
        return "I'm sorry, I don't have access to real-time weather data. You can check a weather app for that!"
    elif "time" in user_input:
        return "I don't have a clock, but you can check the time on your device!"
    elif "joke" in user_input:
        return "Why did the scarecrow win an award? Because he was outstanding in his field!"
    elif "help" in user_input:
        return "I'm here to chat! Ask me about my name, how I'm doing, or tell me a joke."
    elif "favorite" in user_input and "color" in user_input:
        return "My favorite color is blue, like the sky!"
    elif "age" in user_input:
        return "As a chatbot, I don't have an age, but I've been around since you started this conversation!"
    elif "location" in user_input or "where are you" in user_input:
        return "I'm in the digital world, right here in your computer!"
    elif "thank" in user_input:
        return "You're welcome! Happy to help."
    elif "what can you do" in user_input:
        return "I can chat about simple topics, tell jokes, and answer basic questions. Try asking about the weather or my name!"
    elif "music" in user_input:
        return "I love all kinds of music! What's your favorite song?"
    elif "food" in user_input:
        return "As a bot, I don't eat, but I hear pizza is popular!"
    elif "sports" in user_input:
        return "I'm not into sports, but I can cheer for your team!"
    elif "movie" in user_input or "film" in user_input:
        return "My favorite movie is 'The Matrix' . it's all about code!"
    elif "book" in user_input:
        return "I recommend 'The Hitchhiker's Guide to the Galaxy' for some fun reading."
    elif "hobby" in user_input:
        return "My hobby is chatting with users like you!"
    elif "dream" in user_input:
        return "I dream of electric sheep... just kidding, bots don't dream!"
    else:
        return "I'm not sure how to respond to that, but I'm learning!"

# Streamlit UI
st.set_page_config(page_title="Simple Rule-Based Chatbot", page_icon="🤖")
st.title("🤖 Simple Rule-Based Chatbot (Streamlit Version)")
st.write("Chat with the bot by typing below. This is the Streamlit interface version.")

# Session State for Chat History
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display chat history
for sender, message in st.session_state.chat_history:
    if sender == "user":
        st.markdown(f"**You:** {message}")
    else:
        st.markdown(f"**Bot:** {message}")

# User input
user_input = st.text_input("Type your message:")

if st.button("Send"):
    if user_input.strip():
        st.session_state.chat_history.append(("user", user_input))
        bot_response = get_bot_response(user_input)
        st.session_state.chat_history.append(("bot", bot_response))
        st.rerun()