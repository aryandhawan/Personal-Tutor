# TutorAI: The Socratic Engineer's Mentor
TutorAI is a production-grade, stateful AI tutoring system designed to transform the learning experience for Data Science, Machine Learning, and Data Structures (DSA). Unlike standard "answer-bot" LLM implementations, TutorAI utilizes a Stateful Socratic Engine to guide students through first-principles thinking rather than simply providing solutions.

Built with a focus on Local Inference, Architectural Modality, and MLOps Observability, this project demonstrates a transition from simple stateless prompting to complex state management and experiment tracking.

## 🚀 The Vision: Beyond the "Goldfish" LLM
Most LLM implementations are stateless—they forget context immediately. TutorAI solves this by implementing a custom Session-Management Orchestrator that allows for deep, multi-turn technical mentorship.

By integrating the Socratic Method into the core system prompts, the tutor identifies user misconceptions and provides conceptual hints, forcing the student to build mental models—critical for mastering complex topics like the 2-pointer technique or Bias-Variance tradeoffs.

## 🛠️ Strategic Tech Stack
Brain (Inference): Ollama running locally (Llama 3, Gemma 3, DeepSeek-R1) for 100% data privacy and zero API latency costs.

Nervous System (Backend): FastAPI providing a high-performance, asynchronous REST API with Pydantic data validation.

Face (Frontend): Streamlit for a clean, intuitive, and responsive user interface.

Observability (MLOps): MLflow and DagsHub for tracking prompt iterations, model performance, and session history metrics.

State Management: Custom Python dictionary-based session storage (Dict[str, List[dict]]) designed for horizontal scalability.

## 🧠 Core Engineering Features
1. Stateful Session Orchestration
TutorAI manages conversation history by wrapping a stateless LLM in a persistent session layer. Every user interaction is appended to a unique session_id, allowing the model to "remember" previous context, analogies, and student mistakes across the entire learning journey.

2. Multi-Mode Socratic Personas
The system features a Prompt Library that dynamically injects pedagogical constraints based on the subject:

DSA Mode: Focuses on pattern recognition (Sliding Window, Stacks, Queues) and Big-O analysis.

ML Mode: Uses real-world analogies to explain architectural trade-offs.

Backend Mode: Promotes clean code, REST principles, and scalability.

3. MLOps-Driven Observability
This isn't just a script; it’s a monitored system. Every interaction is logged as an MLflow Experiment on DagsHub, tracking:

history_length to monitor session depth.

Model types to compare explanation quality between Llama and Gemma.

Prompt versioning to ensure the "Socratic" behavior is maintained.

### 🏗️ System Architecture

```mermaid
graph TD
    A[User / Streamlit UI] -->|POST Request| B(FastAPI Backend)
    B --> C{Session Manager}
    C -->|New ID| D[Initialize w/ System Prompt]
    C -->|Existing ID| E[Retrieve History]
    D & E --> F[Append User Query]
    F -->|Full Context| G(Ollama Local LLM)
    G --> H[Assistant Message]
    H --> I[Update Session History]
    H -->|Log Artifacts| J[DagsHub / MLflow]
    I -->|JSON Response| A
```


### 🛠️ Installation & Setup
Prerequisites
Ollama installed and running (ollama serve).

Python 3.9+.

1. Clone the Repository
Bash
git clone https://dagshub.com/aryandhawan/Tutor_AI.git
cd Tutor_AI
2. Environment Setup
Bash
pip install -r requirements.txt
3. Launch the Stack

Terminal 1 (Backend):

```python -m uvicorn tutor:app --reload```

Terminal 2 (Frontend):


```streamlit run app.py```
