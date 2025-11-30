# Robot Management API

Simple REST API built with **FastAPI** to manage robots, their statuses, and logs.
---

## Setup & Run (Local)

1. Clone the repo:

   ```bash
   git clone <your-github-url>.git
   cd <dir>
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
  
   ```bash
   Linux: source venv/bin/activate    
   Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a new file with `.env` name:
    Define the API key in that file. See `.env.example` for reference.

6. Run the app:
   ```bash
   uvicorn app.main:app --reload
   ```

7. You can also access Swagger UI at 
   ```bash
   http://localhost:8000/docs
   ```