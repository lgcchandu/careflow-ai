import os, sqlite3
from contextlib import contextmanager
from datetime import date
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal
app = FastAPI(title="CareFlow AI")
@contextmanager
def db():
    url=os.getenv("DATABASE_URL")
    if url:
        import psycopg
        from psycopg.rows import dict_row
        conn=psycopg.connect(url,row_factory=dict_row)
    else:
        conn=sqlite3.connect(os.getenv("SQLITE_PATH","careflow.db")); conn.row_factory=sqlite3.Row
    try:
        conn.execute("CREATE TABLE IF NOT EXISTS appointments (id VARCHAR(40) PRIMARY KEY, department VARCHAR(80) NOT NULL, visit_date VARCHAR(10) NOT NULL, status VARCHAR(20) NOT NULL)")
        yield conn
        conn.commit()
    finally: conn.close()
def query(conn, sql, args=()):
    return conn.execute(sql.replace("?","%s") if os.getenv("DATABASE_URL") else sql,args)
class Appointment(BaseModel):
    id: str = Field(pattern=r"^DEMO-[0-9]{1,8}$")
    department: Literal["General care","Cardiology","Orthopedics"]
    visit_date: date
    status: Literal["Pending","Completed","Cancelled"] = "Pending"
class Status(BaseModel):
    status: Literal["Pending","Completed","Cancelled"]
@app.get('/health')
def health(): return {"status":"ok"}
@app.get('/appointments')
def appointments():
    with db() as c: return [dict(x) for x in query(c,"SELECT * FROM appointments ORDER BY id").fetchall()]
@app.post('/appointments',status_code=201)
def create(a: Appointment):
    with db() as c:
        result=query(c,"INSERT INTO appointments VALUES (?,?,?,?) ON CONFLICT (id) DO NOTHING",(a.id,a.department,str(a.visit_date),a.status))
        if result.rowcount==0: raise HTTPException(409,"Duplicate ID")
    return a
@app.patch('/appointments/{id}')
def update(id:str,s:Status):
    with db() as c:
        if query(c,"UPDATE appointments SET status=? WHERE id=?",(s.status,id)).rowcount==0: raise HTTPException(404,"Not found")
    return {"id":id,"status":s.status}
@app.post('/seed')
def seed():
    with db() as c:
        for i in range(1,31):
            query(c,"INSERT INTO appointments VALUES (?,?,?,?) ON CONFLICT (id) DO NOTHING",(f"DEMO-{i}",["General care","Cardiology","Orthopedics"][i%3],str(date.today()),["Pending","Completed","Completed"][i%3]))
    return {"seeded":True}
@app.get('/analytics')
def analytics():
    rows=appointments(); counts={s:sum(x['status']==s for x in rows) for s in ['Pending','Completed','Cancelled']}
    return {"total":len(rows),**counts,"source":"operational database"}
@app.get('/summary')
def summary():
    a=analytics(); prompt=f"Synthetic appointment counts: {a['total']} total, {a['Pending']} pending, {a['Completed']} completed, {a['Cancelled']} cancelled. Summarize administrative workload only. No clinical advice."
    if os.getenv('OPENAI_API_KEY'):
        from openai import OpenAI
        try:
            result=OpenAI().responses.create(model=os.getenv('AI_MODEL','gpt-4.1-mini'),input=prompt,max_output_tokens=150)
            return {"summary":result.output_text,"mode":"LLM","human_review_required":True}
        except Exception: pass
    return {"summary":f"{a['Completed']} of {a['total']} visits completed. Review {a['Pending']} pending appointments.","mode":"rule-based fallback","human_review_required":True}
