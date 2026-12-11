from contextlib import contextmanager
from pathlib import Path
import os, sqlite3, json, base64, binascii
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

DB = Path(os.environ.get('STYLE_DB', Path(__file__).with_name('style.sqlite3')))
app = FastAPI(title='Style Companion — local prototype')

@contextmanager
def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    try:
        conn.executescript('''CREATE TABLE IF NOT EXISTS profile (id INTEGER PRIMARY KEY CHECK(id=1), data TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS folders (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
        CREATE TABLE IF NOT EXISTS looks (id INTEGER PRIMARY KEY, folder_id INTEGER NOT NULL REFERENCES folders(id) ON DELETE CASCADE, title TEXT NOT NULL, notes TEXT NOT NULL, image TEXT NOT NULL, source TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, role TEXT NOT NULL, content TEXT NOT NULL);''')
        yield conn
        conn.commit()
    finally:
        conn.close()

class Profile(BaseModel):
    style: str = Field('', max_length=2000)
    brands: str = Field('', max_length=2000)
    lifestyle: str = Field('', max_length=2000)
    budget: str = Field('', max_length=500)
    frame: str = Field('', max_length=2000)
    silhouettes: str = Field('', max_length=2000)
    avoid: str = Field('', max_length=2000)
    pieces: str = Field('', max_length=4000)

class Folder(BaseModel):
    name: str = Field(min_length=1,max_length=80)

class Look(BaseModel):
    folder_id: int
    title: str = Field(min_length=1,max_length=120)
    notes: str = Field('',max_length=2000)
    image: str = Field('',max_length=4_300_000)
    permission: bool = False

class Message(BaseModel):
    content: str = Field(min_length=1,max_length=4000)

@app.get('/api/profile')
def get_profile():
    with db() as c:
        row=c.execute('SELECT data FROM profile WHERE id=1').fetchone()
        return json.loads(row['data']) if row else Profile().model_dump()

@app.put('/api/profile')
def put_profile(p: Profile):
    with db() as c:
        c.execute('INSERT INTO profile VALUES (1,?) ON CONFLICT(id) DO UPDATE SET data=excluded.data',(p.model_dump_json(),))
    return p

@app.get('/api/folders')
def folders():
    with db() as c:
        return [dict(f) | {'looks':[dict(l) for l in c.execute('SELECT * FROM looks WHERE folder_id=? ORDER BY id DESC',(f['id'],))]} for f in c.execute('SELECT * FROM folders ORDER BY id')]

@app.post('/api/folders',status_code=201)
def create_folder(f: Folder):
    name=f.name.strip()
    if not name: raise HTTPException(422,'Enter a folder name.')
    with db() as c:
        try: cur=c.execute('INSERT INTO folders(name) VALUES (?)',(name,))
        except sqlite3.IntegrityError: raise HTTPException(409,'Folder already exists.')
        return {'id':cur.lastrowid,'name':name,'looks':[]}

@app.post('/api/looks',status_code=201)
def create_look(l: Look):
    if not l.title.strip(): raise HTTPException(422,'Enter a title.')
    if l.image:
        if not l.permission: raise HTTPException(422,'Confirm permission to store this image.')
        try:
            prefix, encoded=l.image.split(',',1)
            raw=base64.b64decode(encoded,validate=True)
            valid=(prefix=='data:image/png;base64' and raw.startswith(b'\x89PNG\r\n\x1a\n')) or (prefix=='data:image/jpeg;base64' and raw.startswith(b'\xff\xd8\xff')) or (prefix=='data:image/webp;base64' and raw[:4]==b'RIFF' and raw[8:12]==b'WEBP')
            if not valid or len(raw)>3_000_000: raise ValueError()
        except (ValueError,binascii.Error): raise HTTPException(422,'Use PNG, JPEG or WebP, at most 3 MB.')
    with db() as c:
        if not c.execute('SELECT 1 FROM folders WHERE id=?',(l.folder_id,)).fetchone(): raise HTTPException(404,'Folder not found.')
        cur=c.execute('INSERT INTO looks(folder_id,title,notes,image,source) VALUES (?,?,?,?,?)',(l.folder_id,l.title.strip(),l.notes,l.image,'user_upload' if l.image else 'text_note'))
        return {'id':cur.lastrowid}

@app.delete('/api/looks/{look_id}')
def delete_look(look_id:int):
    with db() as c: c.execute('DELETE FROM looks WHERE id=?',(look_id,))
    return {'ok':True}

@app.delete('/api/folders/{folder_id}')
def delete_folder(folder_id:int):
    with db() as c: c.execute('DELETE FROM folders WHERE id=?',(folder_id,))
    return {'ok':True}

@app.get('/api/messages')
def messages():
    with db() as c: return [dict(m) for m in c.execute('SELECT * FROM messages ORDER BY id')]

@app.post('/api/messages')
def chat(m: Message):
    if not m.content.strip(): raise HTTPException(422,'Enter a message.')
    # Deliberately a demo, not an AI response. Model integration is milestone 2.
    reply='Your message has been saved. This is a local interface demo; AI styling and automatic memory extraction are not connected yet. You can edit your style and fit profile or save inspiration in your lookbook now.'
    with db() as c:
        c.execute('INSERT INTO messages(role,content) VALUES (?,?)',('user',m.content.strip()))
        c.execute('INSERT INTO messages(role,content) VALUES (?,?)',('assistant',reply))
    return messages()

@app.delete('/api/messages')
def clear_chat():
    with db() as c: c.execute('DELETE FROM messages')
    return {'ok':True}
