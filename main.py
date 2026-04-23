import requests
import json
import ast
from sentence_transformers import SentenceTransformer, util
import os
from dotenv import load_dotenv

# config
load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# embedding model
embed_model = SentenceTransformer('all-MiniLM-L6-v2')

# skill extraction via LLm
def extract_skills_llm(text):

    prompt = f"""
    Extract all relevant technical and soft skills from the following text.

    STRICT RULES:
    - Return ONLY a valid Python list
    - No explanation
    - No extra text
    - Example format: ["python", "machine learning", "aws"]

    Text:
    {text}
    """

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        data=json.dumps({
            "model": "openai/gpt-4o-mini",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        })
    )

    try:
        output_text = response.json()["choices"][0]["message"]["content"]

        print("LLM RAW OUTPUT:", output_text)

        start = output_text.find("[")
        end = output_text.rfind("]") + 1

        if start != -1 and end != -1:
            clean_list_str = output_text[start:end]
            skills = ast.literal_eval(clean_list_str)
            return [s.lower() for s in skills]

    except Exception as e:
        print("Error parsing LLM output:", e)

    return []


# matching function

def match_resume(resume_text, jd_text):

    # Skill Extraction
    resume_skills = extract_skills_llm(resume_text)
    jd_skills = extract_skills_llm(jd_text)

    # Embedding Similarity
    emb_resume = embed_model.encode(resume_text, convert_to_tensor=True)
    emb_jd = embed_model.encode(jd_text, convert_to_tensor=True)

    similarity_score = util.cos_sim(emb_resume, emb_jd).item()

    # Skill Matching
    matched_skills = list(set(resume_skills) & set(jd_skills))
    missing_skills = list(set(jd_skills) - set(resume_skills))

    if len(jd_skills) > 0:
        skill_match_percent = len(matched_skills) / len(jd_skills)
    else:
        skill_match_percent = 0

    # Weighted Score
    final_score = 0.6 * similarity_score + 0.4 * skill_match_percent

    result = {
        "similarity_score": float(similarity_score),
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_percent": float(skill_match_percent),
        "final_score": float(final_score),
    }

    return result


if __name__ == "__main__":

    resume = """
    Python developer with experience in machine learning, NLP, SQL and AWS.
    """

    jd = """
    Looking for a candidate with Python, machine learning, Docker and AWS skills.
    """

    output = match_resume(resume, jd)
    print(json.dumps(output, indent=2))