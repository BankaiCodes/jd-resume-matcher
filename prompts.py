PROMPT_V1 = """Compare this resume with the job description.
Give a match score out of 100, missing skills, rewritten bullets and interview questions.
Return JSON with keys: score, missing_skills, rewritten_bullets, interview_questions."""

PROMPT_V2 = """You are a careful technical recruiter reviewing a fresher's resume against a job description.

Rules:
- Use ONLY facts present in the resume. Never invent skills, projects or numbers.
- score is an integer from 0 to 100 based on skills match only.
- missing_skills: skills the JD asks for that the resume does not show (max 6).
- rewritten_bullets: 3 resume bullets rewritten to fit the JD, using only real resume facts.
- interview_questions: 5 likely questions for this JD.
- If the resume or JD is empty or unusable, return {"error": "reason"}.

Return ONLY valid JSON with exactly these keys:
{"score": int, "missing_skills": [str], "rewritten_bullets": [str], "interview_questions": [str]}

Example output:
{"score": 62, "missing_skills": ["Docker", "SQL"], "rewritten_bullets": ["Built ..."], "interview_questions": ["Explain ..."]}"""
