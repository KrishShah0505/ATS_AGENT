import os
from groq import Groq
from dotenv import load_dotenv
import json

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "llama-3.3-70b-versatile"

def safe_json_load(text):

    import json
    import re

    try:
        return json.loads(text)

    except:
        # try extracting JSON from messy output
        match = re.search(r'\{.*\}', text, re.DOTALL)

        if match:
            return json.loads(match.group())

        raise Exception("Invalid JSON from Groq:\n" + text)


def ask_groq(system_prompt, user_content):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role":"system","content":system_prompt},
            {"role":"user","content":user_content}
        ],
        response_format={"type": "json_object"}  # IMPORTANT
    )

    content = response.choices[0].message.content

    print("GROQ RAW RESPONSE:", content)  # debug

    return content


# ATS SCORER (LLM acting as ATS)
def ats_score(data):

    system_prompt = """
    You are an Applicant Tracking System (ATS).
    Analyse the resume and return ONLY JSON:

    {
      "score": number (0-100),
      "missing_keywords": [],
      "feedback": "short explanation"
    }
    """

    result = ask_groq(system_prompt, json.dumps(data))
    return safe_json_load(result)



# ENHANCEMENT AGENT
def enhance_resume(data):

    system_prompt = """
    You are an expert resume optimizer.
    Improve grammar, phrasing, ATS keywords,
    and professional tone.

    Return ONLY valid JSON.
    """

    result = ask_groq(system_prompt, json.dumps(data))
    return safe_json_load(result)


