
import re
import PyPDF2


def extract_resume_text(pdf_file):
    """
    Extract text from an uploaded PDF resume.
    """

    reader = PyPDF2.PdfReader(pdf_file)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    return resume_text


SKILL_DATABASE = {
    "Java": ["core java", "java"],
    "Python": ["python"],
    "Spring Boot": ["spring boot"],
    "Spring Security": ["spring security"],
    "React": ["react", "react.js", "react.tsx"],
    "JavaScript": ["javascript", "js"],
    "HTML": ["html", "html5"],
    "CSS": ["css", "css3"],
    "SQL": ["sql"],
    "MySQL": ["mysql"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MongoDB": ["mongodb"],
    "Hibernate": ["hibernate"],
    "REST API": ["rest api", "restful api"],
    "Docker": ["docker"],
    "Git": ["git", "github"],
    "AWS": ["aws", "amazon web services"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "NLP": ["nlp", "natural language processing"],
    "TensorFlow": ["tensorflow"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Pandas": ["pandas"]
}


def extract_skills(text):
    text = text.lower()

    found_skills = []

    for skill, aliases in SKILL_DATABASE.items():

        for alias in aliases:

            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text):
                found_skills.append(skill)
                break

    return found_skills

def compare_skills(resume_skills, job_skills):
    resume_set = set(resume_skills)
    job_set = set(job_skills)
    
    matched_skills=resume_set.intersection(job_set)
    missing_skills = job_set.difference(resume_set)
    
    if len(job_set)==0:
        match_percentage=0
        
    else:
        match_percentage = (len(matched_skills)/len(job_set))*100   
        
        
        return{
            "matched_skills":sorted(matched_skills),
            "missing_skills":sorted(missing_skills),
            "match_percentage":round(match_percentage, 2)
        }
      
