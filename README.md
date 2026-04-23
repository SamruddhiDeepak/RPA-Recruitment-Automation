# Resume Screening and Candidate Ranking System

This project presents an intelligent recruitment automation system that combines RPA with NLP techniques to streamline the candidate screening process. The system automates resume intake, performs semantic matching with job descriptions, and ranks candidates based on relevance. The solution integrates UiPath for workflow automation and Python for AI-driven analysis, enabling efficient and consistent evaluation of candidates.

---
## Project Structure

```bash
├── main.py              # Core script (LLM + embeddings + scoring)
├── requirements.txt     # Dependencies
├── .env                 # API key (create one yourself)
└── README.md
```
---
## Setup Instructions

1. Clone Repository
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```

2. Create Virtual Environment
```bash
python -m venv venv
```

3. Activate Environment
```bash
Windows:
venv\Scripts\activate
Mac/Linux:
source venv/bin/activate
```
4. Install Dependencies
```bash
pip install -r requirements.txt
```
5. Configure Environment Variables
Create a .env file in the root directory:
```bash
touch .env
```
6. Add the following:
```bash
OPENROUTER_API_KEY=your_api_key_here
```
7. Run the Project
```bash
python main.py
```
