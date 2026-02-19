def build_prompt(resume_text, job_description):
    prompt = f"""
    Please analyze the following resume in the context of the job description provided. Strictly check every single line in the job description and analyze the resume for exact matches. Maintain high ATS standards and give scores only to the correct matches. Focus on missing core skills and soft skills. Provide the following details:
    1. The match percentage of the resume to the job description.
    2. A list of missing keywords.
    3. Final thoughts on the resume's overall match with the job description in 3 lines.
    4. Recommendations on how to add the missing keywords and improve the resume in 3-4 points with examples.
    Job Description: {job_description}
    Resume: {resume_text}
    """
    return prompt

def build_resume_review_prompt(resume_text):
    prompt = f"""
    Please analyze the following resume without a specific job description. Provide the following details:
    1. An overall score out of 10 for the resume.
    2. Suggestions for improvements based on the following criteria:
       - Impact (quantification, repetition, verb usage, tenses, responsibilities, spelling & consistency)
       - Brevity (length, bullet points, filler words)
       - Style (buzzwords, dates, contact details, personal pronouns, active voice, consistency)
       - Sections (summary, education, skills, unnecessary sections)
    3. A cumulative assessment of all the above fields.
    4. Recommendations for improving the resume in 3-4 points with examples.
    Resume: {resume_text}
    """
    return prompt

def build_rewrite_prompt(resume_text, job_description=None):
    if job_description:
        return f"""
Rewrite this resume to better match the job description.
Improve impact, clarity, and keyword optimization.

Resume:
{resume_text}

Job Description:
{job_description}
"""
    else:
        return f"""
Rewrite this resume to improve clarity, impact, and ATS optimization.
Make bullet points achievement-focused.
Keep it professional.

Resume:
{resume_text}
"""


def build_interview_prompt(resume_text, job_description=None):
    if job_description:
        return f"""
Generate 10 technical interview questions based on this resume and job description.
Include a mix of:
- Technical questions
- Scenario-based questions
- Behavioral questions

Resume:
{resume_text}

Job Description:
{job_description}
"""
    else:
        return f"""
Generate 10 interview questions based on this resume.
Include technical and behavioral questions.

Resume:
{resume_text}
"""