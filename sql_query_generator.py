import gradio as gr
from groq import Groq
import os

load_dotenv()  # reads your .env file

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
default_table_info = """
table: employees
columns: id, name, age, salary, department, joining_date

table: departments
columns: id, department_name, manager_name, budget
"""

def generate_sql(user_question, table_info):
    if not user_question.strip():
        return "Please enter a question."

    prompt = f"""
You are an expert SQL developer.
Convert the plain english question into a valid SQL Query.

Table information:
{table_info}

User question:
{user_question}

RULES:
- Return ONLY the sql query
- Use uppercase for sql keywords like SELECT, FROM, WHERE
- Add comments if the query is complex
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

demo = gr.Interface(
    fn=generate_sql,
    inputs=[
        gr.Textbox(label="Your Question", lines=3),
        gr.Textbox(label="Table Information", value=default_table_info, lines=8)
    ],
    outputs=gr.Code(label="Generated SQL Query", language="sql"),
    title="Text to SQL Generator"
)

demo.launch()