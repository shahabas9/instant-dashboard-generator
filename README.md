# 📊 Instant Dashboard Generator

> Transform your JSON data into beautiful, interactive dashboards instantly using AI-powered generation.

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg?style=for-the-badge&logo=python)](https://www.python.org/)
[![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai)](https://openai.com/)

## ✨ Features

- 🤖 **AI-Powered Generation**: Leverages OpenAI Agents to intelligently create dashboard layouts
- 📈 **Data-Driven**: Automatically visualizes your JSON data without manual coding
- 🎨 **Customizable Design**: Describe your desired dashboard appearance in natural language
- ⚡ **Real-time Preview**: Instant iframe-based rendering of generated dashboards
- 🔌 **RESTful API**: Clean FastAPI backend with CORS support
- 🎯 **No JavaScript Required**: Pure HTML/CSS output for maximum compatibility

## 🏗️ Architecture

```
instant_dashboard/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── src/
│   ├── agent.py           # OpenAI Agent configuration
│   ├── prompt.py          # AI agent instructions
│   ├── schemas.py         # Pydantic models
│   └── utils.py           # Utility functions
└── static/
    ├── index.html         # Frontend UI
    ├── script.js          # Client-side logic
    └── styles.css         # UI styling
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- [Ollama](https://ollama.ai/) running locally (or compatible OpenAI API endpoint)
- Qwen3-Coder model (or similar LLM)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd instant_dashboard
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` with your configuration:
   ```env
   OLLAMA_BASE_URL=http://localhost:11434/v1
   OLLAMA_API_KEY=ollama
   MODEL_NAME=qwen3-coder:480b-cloud
   ```

5. **Start the application**
   ```bash
   uvicorn main:app --reload
   ```

6. **Open your browser**
   Navigate to `http://localhost:8000`

## 📖 Usage

### Web Interface

1. **Paste your JSON data** into the text area
2. **Describe your dashboard** (e.g., "Create a sales dashboard with cards showing totals and a table")
3. **Click Generate** and watch your dashboard appear!

### API Endpoint

**POST** `/generate`

**Request Body:**
```json
{
  "json_input": "{\"sales\": [{\"product\": \"Widget\", \"amount\": 100}]}",
  "prompt": "Create a modern dashboard with sales metrics"
}
```

**Response:**
```json
{
  "html": "<html>...</html>"
}
```

**Example with cURL:**
```bash
curl -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "json_input": "{\"revenue\": 50000, \"users\": 1200}",
    "prompt": "Show revenue and user count in colorful cards"
  }'
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OLLAMA_BASE_URL` | Base URL for Ollama API | `http://localhost:11434/v1` |
| `OLLAMA_API_KEY` | API key for authentication | `ollama` |
| `MODEL_NAME` | LLM model to use | `qwen3-coder:480b-cloud` |

### Supported Models

- Qwen3-Coder (recommended)
- Any OpenAI-compatible model with code generation capabilities

## 🎯 How It Works

1. **User Input**: You provide JSON data and a natural language description
2. **AI Processing**: The OpenAI Agent analyzes your data and requirements
3. **HTML Generation**: The agent creates a complete HTML dashboard with embedded CSS
4. **Rendering**: The generated HTML is displayed in an iframe for instant preview

### Agent Instructions

The AI agent follows strict guidelines:
- ✅ Uses only provided JSON data (no hallucination)
- ✅ Generates valid HTML with embedded CSS
- ✅ Follows user's design instructions
- ✅ Calculates totals/aggregations from data
- ❌ No JavaScript in output
- ❌ No markdown formatting
- ❌ No explanatory text

## 📦 Dependencies

```
openai==1.85.0
openai-agents==0.0.17
openapi-core==0.19.5
openapi-schema-validator==0.6.3
opentelemetry-api==1.34.1
python-dotenv==1.1.0
fastapi
uvicorn
```

## 🛠️ Development

### Running in Development Mode

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Project Structure Details

- **`main.py`**: FastAPI application with CORS middleware and static file serving
- **`src/agent.py`**: Configures the OpenAI Agent with Ollama backend
- **`src/prompt.py`**: Contains the system instructions for the AI agent
- **`src/schemas.py`**: Pydantic models for request/response validation
- **`src/utils.py`**: JSON parsing and utility functions
- **`static/`**: Frontend assets (HTML, CSS, JavaScript)



## 🙏 Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Powered by [OpenAI Agents](https://github.com/openai/openai-python)
- LLM inference via [Ollama](https://ollama.ai/)
- Model: Qwen3-Coder

## 📧 Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Made with ❤️ by Shahabas**
