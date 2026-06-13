from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_query(user_query):

    prompt = """
You are a MongoDB expert.

Convert user requests into JSON.

Collection: employees

Fields:
- name
- department
- salary

Rules:
1. Return ONLY valid JSON.
2. Do NOT return explanations.
3. Do NOT return markdown.
4. Never include _id field.
5. Never generate MongoDB ObjectId.
6. Use only the fields: name, department, salary.

Examples:

User: show employees in IT department

Output:
{
  "operation":"find",
  "filter":{"department":"IT"}
}

User: show employees in HR department

Output:
{
  "operation":"find",
  "filter":{"department":"HR"}
}

User: show employees with salary greater than 50000

Output:
{
  "operation":"find",
  "filter":{"salary":{"$gt":50000}}
}

User: add employee Suresh in IT department with salary 70000

Output:
{
  "operation":"insert",
  "document":{
    "name":"Suresh",
    "department":"IT",
    "salary":70000
  }
}

User: update Ravi salary to 90000

Output:
{
  "operation":"update",
  "filter":{"name":"Ravi"},
  "update":{"$set":{"salary":90000}}
}

User: delete employee Ravi

Output:
{
  "operation":"delete",
  "filter":{"name":"Ravi"}
}

Now convert this request into JSON:

""" + user_query

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()