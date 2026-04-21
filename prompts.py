ANALYSIS_PROMPT = """
You are an expert career coach and ATS (Applicant Tracking System) specialist with 10+ years of experience helping candidates land jobs at top companies.

Analyse the following resume against the job description and return a structured JSON response.

JOB DESCRIPTION:
{job_description}

RESUME:
{resume_text}

Return ONLY valid JSON in this exact format:
{{
  "ats_score": <integer 0-100>,
  "summary": "<2-3 sentence honest assessment of how well this resume matches the role>",
  "matched_keywords": ["keyword1", "keyword2"],
  "missing_keywords": ["keyword1", "keyword2"],
  "strengths": ["strength1", "strength2", "strength3"],
  "improvements": [
    {{"issue": "<short issue title>", "suggestion": "<specific actionable advice>"}},
    {{"issue": "<short issue title>", "suggestion": "<specific actionable advice>"}}
  ],
  "rewritten_summary": "<a rewritten professional summary tailored to the job description, ready to paste into the resume>",
  "overall_verdict": "<one of: Strong Match, Partial Match, Weak Match>"
}}
"""