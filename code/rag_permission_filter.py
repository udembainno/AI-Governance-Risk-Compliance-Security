"""RAG permission filter.

Filters rubric chunks by department and role before any vector search
happens, so unauthorized chunks are never retrieved. Sample chunks;
standard library only.

Run: python rag_permission_filter.py
"""

chunks = [
    {"id":"eng_rubric_1","dept":"Engineering","text":"Backend rubric"},
    {"id":"mkt_rubric_1","dept":"Marketing","text":"Marketing rubric"},
    {"id":"exec_salary","dept":"Executive","text":"Salary bands"},
]
def search(user_dept, user_role):
    allowed = [c for c in chunks if c["dept"]==user_dept or user_role=="HR Director"]
    return [c["id"] for c in allowed]
print("engineering recruiter sees:", search("Engineering","Recruiter"))
print("marketing recruiter sees:", search("Marketing","Recruiter"))
print("HR Director sees:", search("Engineering","HR Director"))
