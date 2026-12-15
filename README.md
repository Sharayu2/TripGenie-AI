# ✈️ TripGenie AI – Multi-Agent Intelligent Travel Planner

TripGenie AI is an intelligent travel planning application that generates personalized travel itineraries using multiple AI agents. It helps users plan trips based on their destination, budget, travel duration, number of travellers, and preferences.

The application combines **CrewAI, Hybrid RAG, MCP, LangChain, and Streamlit** to provide destination research, weather information, day-wise itineraries, and estimated budget breakdowns.

## ✨ Features

- **Personalized Trip Planning:** Generate travel plans based on user preferences.
- **Multi-Agent Collaboration:** Four specialized AI agents work together to create a complete travel plan.
- **Hybrid RAG:** Retrieves information from local destination guides using ChromaDB and falls back to LLM knowledge when a guide is unavailable.
- **Weather Integration:** Uses an MCP weather server to retrieve forecast information.
- **Budget Estimation:** Provides estimated travel expenses in INR.
- **Input Validation:** Uses Pydantic to validate travel details before generating a plan.
- **Interactive UI:** Simple and user-friendly Streamlit interface.

## 🤖 AI Agents

| Agent | Responsibility |
|---|---|
| Destination Research Agent | Researches attractions, food, activities and weather |
| Itinerary Planner Agent | Creates a day-wise travel itinerary |
| Budget Analyst Agent | Estimates expenses and compares them with the budget |
| Travel Assistant Agent | Combines the outputs into a final travel plan |

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Multi-Agent Framework:** CrewAI
- **LLM:** OpenAI GPT-4o-mini
- **RAG:** LangChain, ChromaDB
- **Embeddings:** OpenAI text-embedding-3-small
- **MCP:** Open-Meteo Weather MCP Server
- **Validation:** Pydantic

## 🏗️ Project Architecture

1. User enters trip details through the Streamlit interface.
2. Pydantic validates the input.
3. Hybrid RAG searches local travel guides stored in ChromaDB.
4. If no destination guide is available, the system uses the LLM's general knowledge.
5. The Destination Research Agent gathers destination and weather information.
6. The Itinerary Planner Agent creates a day-wise itinerary.
7. The Budget Analyst Agent estimates travel expenses.
8. The Travel Assistant Agent generates the final travel plan.
9. Streamlit displays the generated result.

## 📁 Project Structure

```text
TripGenie-AI/
│
├── agents/
│   └── crew_workflow.py
│
├── data/
│   └── travel_guides/
│
├── rag/
│   ├── document_loader.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── hybrid_retriever.py
│
├── mcp_tools/
│   └── weather_config.py
│
├── guardrails/
│   └── validation.py
│
├── app.py
├── requirements.txt
├── .env
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd TripGenie-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key
```

Never share or upload your API key.

### 5. Prepare the travel guide database

Run:

```bash
python -m rag.document_loader
```

Then run:

```bash
python -m rag.vector_store
```

### 6. Start the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🌍 Example Use Case

- Starting Location: Pune
- Destination: Goa
- Duration: 3 Days
- Travellers: 2
- Budget: ₹15,000
- Travel Style: Relaxation
- Preferences: Beaches and Local Food

TripGenie AI generates a personalized itinerary, weather information, estimated budget and travel recommendations.

## 🔮 Future Improvements

- Add more destination travel guides.
- Improve itinerary presentation and customization.
- Deploy the application online.

## 👩‍💻 Author

**Sharayu Salokhe**

Electronics and Telecommunication Engineering Graduate

Interested in Data Analytics, Python, AI and Generative AI.
