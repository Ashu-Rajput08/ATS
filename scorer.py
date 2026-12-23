import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ALIASES = {'JavaScript':['JS'], 'Machine Learning':['ML'], 'REST API':['REST APIs','RESTful API','RESTful APIs'], 'B.Tech':['BTech','Bachelor of Technology'], 'B.E.':['BE','Bachelor of Engineering'], 'AWS':['Amazon Web Services'], 'CI/CD':['continuous integration'], 'React':['React.js','ReactJS'], 'Scikit-learn':['sklearn'], 'PostgreSQL':['Postgres'], 'Natural Language Processing':['NLP'], 'Power BI':['PowerBI'], 'C++':[], 'C#':[]}
SKILLS = sorted(set(ALIASES) | set('Python,Java,SQL,Git,Flask,Django,FastAPI,Docker,Kubernetes,Azure,GCP,HTML,CSS,TypeScript,Node.js,Express,MongoDB,MySQL,PostgreSQL,Redis,Excel,Tableau,Pandas,NumPy,TensorFlow,PyTorch,Statistics,Data Analysis,Deep Learning,Android,Kotlin,Figma,Selenium,pytest,Linux,Bash,Agile,Spark,ETL,Data Structures,Algorithms,Communication,Testing,REST API'.split(',')) - {'B.Tech','B.E.'})

def contains(text, term):
    return any(re.search(r'(?<!\w)'+re.escape(v)+r'(?!\w)',text,re.I) for v in [term]+ALIASES.get(term,[]))

def infer_skills(text):
    required, preferred = [], []
    optional = False
    for line in text.splitlines():
        if re.search(r'\b(preferred|nice.to.have|optional|desirable|bonus)\b',line,re.I): optional=True
        elif re.search(r'\b(required|minimum|must.have|essential|responsibilities)\b',line,re.I): optional=False
        for skill in SKILLS:
            if contains(line,skill): (preferred if optional else required).append(skill)
    return sorted(set(required)), sorted(set(preferred)-set(required))

def score_resume(text, job):
    parts=[]; matched=[]; missing=[]
    for key,label,weight in [('required_skills','Required skills',50),('preferred_skills','Preferred skills',20),('education','Education',10)]:
        terms=list(dict.fromkeys(job.get(key,[])))
        if not terms: continue
        hits=[t for t in terms if contains(text,t)]
        misses=[t for t in terms if t not in hits]
        ratio=bool(hits) if key=='education' else len(hits)/len(terms)
        parts.append((label,100*ratio,weight))
        if key!='education': matched.extend(hits); missing.extend(misses)
    description=job.get('job_description','').strip()
    if description:
        try:
            vectors=TfidfVectorizer(stop_words='english',ngram_range=(1,2)).fit_transform([text,description])
            similarity=float(cosine_similarity(vectors[0],vectors[1])[0,0])*100
        except ValueError: similarity=0
        parts.append(('Text similarity',similarity,20))
    if not parts: raise ValueError('Add job requirements before scoring.')
    total=sum(p[2] for p in parts)
    return {'score':round(sum(p[1]*p[2] for p in parts)/total,1),'breakdown':[(l,round(s,1),round(w/total*100,1)) for l,s,w in parts],'matched':sorted(set(matched)),'missing':sorted(set(missing))}
