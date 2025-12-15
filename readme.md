# Django LLM App (Groq + LangChain)

A minimal Django project that integrates **Groq LLM** using  **LangChain** .
User enters a topic → AI returns a 3-line explanation.

---

## 1. Prerequisites

* Python 3.9+
* pip

---

## 2. Install Dependencies

```bash
pip install django langchain langchain-groq langchain-core langsmith python-dotenv
```

---

## 3. Get API Keys

### Groq API Key (Required)

* Website: [https://console.groq.com](https://console.groq.com/)
* Sign up → API Keys → Generate Key
* Key format: `gsk_...`

### LangChain / LangSmith API Key (Optional)

* Website: [https://smith.langchain.com](https://smith.langchain.com/)
* Sign up → Settings → API Keys
* Key format: `lsv2_...`

---

## 4. Create `.env` File

Create a `.env` file in project root:

```env
GROQ_API_KEY=gsk_your_key_here
LANGCHAIN_API_KEY=lsv2_your_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=DJANGO_LLM_APP
```

---

## 5. Create Django Project

```bash
django-admin startproject llm_project
cd llm_project
python manage.py startapp llm_app
```

Add app in `settings.py`:

```python
INSTALLED_APPS = ['llm_app']
```

Load env variables in `settings.py`:

```python
from dotenv import load_dotenv
load_dotenv()
```

---

## 6. Run Project

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

## 7. Interview One‑Line

> Django app integrated with Groq LLM using LangChain, following clean separation of AI logic and secure API key handling.
>
