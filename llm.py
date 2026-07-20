from openai import OpenAI
from prompt import PROMPT
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def analyze_conversation(conversation):

    response = client.chat.completions.create(

        model="gpt-4.1",

        messages=[

            {
                "role":"system",
                "content":PROMPT
            },

            {
                "role":"user",
                "content":conversation
            }

        ]

    )

    return response.choices[0].message.content