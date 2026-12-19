# Ayyoon AI Assistant

[![Streamlit App](https://streamlit.io)](https://ayyoonaiagentassistant-dyfiyjqzxjgwe2zbpod97x.streamlit.app/)

🚀 **[Live Demo: Open Ayyoon AI Assistant](https://ayyoonaiagentassistant-dyfiyjqzxjgwe2zbpod97x.streamlit.app/)**

I built Ayyoon AI Assistant to have a fast, practical chatbot that handles multiple languages naturally and pulls live information from the web when needed. It runs on Streamlit, uses LangChain for tool routing, and is powered by Google's Gemini model.

## What it does

- **Speaks your language:** Reply in English, Urdu, Roman Urdu, Pashto, or other languages—the assistant matches whatever language and script you type in.
- **Live weather:** Ask for the current weather or multi-day forecast for any city or town (powered by Open-Meteo).
- **Web search:** Pulls recent news and live events using DuckDuckGo search so answers stay current.
- **Follow-up memory:** Keeps track of the last few messages in your chat session, so you can ask follow-up questions like *"what about tomorrow?"* without repeating yourself.
- **Clean dark interface:** Custom-styled Streamlit UI with starter prompt buttons and a live status indicator showing when the agent is thinking or calling a tool.

## Project files

- `app.py` — The Streamlit web app, custom CSS styling, and chat session loop.
- `agent.py` — Sets up the Gemini LLM, LangChain agent, system instructions, and conversation history.
- `tools.py` — Custom Python functions for fetching weather data and running web searches.
- `requirements.txt` — Python packages required to run the project.

## Running it locally

1. **Clone the project**
   ```bash
   git clone https://github.com
   cd your-repo-name
   ```

2. **Set up a virtual environment**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install the required packages**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API key**
   Create a `.env` file in the project folder and add your Google Gemini API key:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

5. **Start the app**
   ```bash
   python -m streamlit run app.py
   ```

## Deploying on Streamlit Cloud

If you want to host this online:
1. Push your code (`app.py`, `agent.py`, `tools.py`, `requirements.txt`, and `README.md`) to a GitHub repository.
2. Connect that repository on [Streamlit Community Cloud](https://streamlit.io).
3. Go to **Settings > Secrets** in your Streamlit dashboard and add:
   ```toml
   GOOGLE_API_KEY = "your_api_key_here"
   ```
4. Deploy the app.

## Author

Built by **Ayyoon Mumtaz**.
