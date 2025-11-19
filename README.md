# Rule-Based Chatbot

A simple, interactive chatbot application built using Python and Streamlit. This rule-based chatbot responds to user queries based on predefined patterns and keywords, providing a conversational experience for basic interactions.

## Features

- **Greeting and Farewell Responses**: Handles hello, goodbye, and similar phrases.
- **Personal Queries**: Responds to questions about the bot's name, status, age, location, and hobbies.
- **Informational Queries**: Provides responses for weather, time, help, and capabilities.
- **Entertainment**: Shares jokes, discusses favorites (e.g., color, movie, book), music, food, sports, and dreams.
- **Interactive UI**: Built with Streamlit for a web-based chat interface with session-based chat history.
- **Extensible Rules**: Easily add new response rules by modifying the `get_bot_response` function.

## Installation

1. Ensure you have Python 3.7 or higher installed on your system.
2. Clone or download the project repository.
3. Navigate to the project directory.
4. Install the required dependencies:

   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the Streamlit application:

   ```
   streamlit run bot.py
   ```

2. Open your web browser and navigate to the provided local URL (typically `http://localhost:8501`).
3. Start chatting by typing messages in the input field and clicking "Send".
4. The chatbot will respond based on the predefined rules, and the conversation history will be displayed.

## Requirements

- Python 3.7+
- Streamlit (specified in `requirements.txt`)

## Project Structure

- `bot.py`: Main application file containing the chatbot logic and Streamlit UI.
- `requirements.txt`: List of Python dependencies.
- `README.md`: This file, providing project documentation.