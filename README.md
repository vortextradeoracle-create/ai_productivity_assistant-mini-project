# AI Productivity Assistant using Groq

## Project Description
This mini project is a simple AI Productivity Assistant built with Python and the Groq LLM API. It takes a productivity-related task from the user, sends it to the Groq model, and returns a clear, structured response. The response is also saved into a text file for future reference.

## Features
- Takes user input from the terminal.
- Calls the Groq LLM API to generate a structured response.
- Loads API key and model name securely from a `.env` file.
- Saves responses with date and task description to `outputs/response.txt`.
- Uses a clean and simple Python script (`main.py`).

## Tech Stack
- Python
- Groq LLM API
- `groq` Python SDK
- `python-dotenv` for environment variables

## Setup Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/vortextradeoracle-create/ai_productivity_assistant-mini-project.git
   cd ai_productivity_assistant
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Environment Variables
Create a `.env` file in the project root with:
```text
GROQ_API_KEY=your_real_groq_api_key_here
MODEL_NAME=llama-3.3-70b-versatile
```
Do not commit this file. Use `.env.example` as a reference. [file:1]

## How to Run
1. Activate the virtual environment:
   ```bash
   venv\Scripts\activate
   ```
2. Run the script:
   ```bash
   python main.py
   ```
3. Enter your productivity task when prompted.

## Example Input
```text
Create a 3-day study plan for Python functions
```

## Example Output (Structure)
The AI response will be structured into:
- Goal  
- Key Steps  
- Suggested Timeline  
- Tools or Resources Needed  
- Final Recommendation  

The full response is printed in the terminal and saved into `outputs/response.txt`. [file:1]

## Learning Outcome
From this project I learned:
- How to use environment variables and `.env` files to store API keys securely.
- How to integrate a Python script with the Groq LLM API.
- How to design prompts to get clear, section-wise answers from an LLM.
- How to save program output to a file and manage a simple project with Git and GitHub. [file:1]