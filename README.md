# 🛢️ Text to SQL Generator

Convert plain English questions into SQL queries instantly using Groq AI!

## Example
Input:
Show all employees earning more than 50000
Output:
```sql
SELECT * FROM employees WHERE salary > 50000;
```

## 🛠️ Tech Stack
- Python
- Groq API (LLaMA 3.3 70B)
- Gradio

## ⚙️ Setup

1. Install dependencies
```bash
pip install gradio groq python-dotenv
```

2. Create a `.env` file and add your Groq API key
GROQ_API_KEY=your-groq-api-key-here

3. Run the app
```bash
python test.py
```

4. Open browser at `http://localhost:7860`

## 🔑 Get Free Groq API Key
Go to https://console.groq.com and sign up for free!

## 👨‍💻 Author
**Your Name**
- LinkedIn: your-linkedin-link
- GitHub: your-github-link

## ⭐ If you found this helpful please give it a star on GitHub!

