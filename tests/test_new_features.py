import base64, io
from PIL import Image, ImageDraw, ImageFont
import fitz
import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend import ai, documents
client=TestClient(app)

def test_consumer():
    assert client.post('/api/ask',json={'question':'consumer complaint'}).json()['answers'][0]['id']=='consumer'
def test_utilities():
    assert client.post('/api/ask',json={'question':'electricity bill'}).json()['answers'][0]['id']=='utilities'
def test_scholarship():
    assert client.post('/api/ask',json={'question':'scholarship'}).json()['answers'][0]['id']=='scholarship'
def test_extract_pdf():
    with fitz.open() as doc:
        doc.new_page().insert_text((72,72),'Amount: INR 850. Due 20/12/2026')
        data=base64.b64encode(doc.tobytes()).decode()
    r=client.post('/api/extract',json={'data':data,'mime':'application/pdf'}); assert r.status_code==200
    assert 'INR 850' in r.json()['text']
@pytest.mark.skipif(not documents.shutil.which('tesseract'),reason='Tesseract not installed')
def test_image_ocr():
    image=Image.new('RGB',(1000,180),'white'); draw=ImageDraw.Draw(image)
    draw.text((30,40),'Electricity bill INR 850',font=ImageFont.truetype('DejaVuSans.ttf',48),fill='black')
    buf=io.BytesIO();image.save(buf,format='PNG')
    r=client.post('/api/extract',json={'data':base64.b64encode(buf.getvalue()).decode(),'mime':'image/png'});assert r.status_code==200
    assert '850' in r.json()['text']
def test_invalid_file():
    assert client.post('/api/extract',json={'data':'invalid@@@','mime':'image/png'}).status_code==422
def test_highlights():
    r=client.post('/api/explain',json={'text':'Bill INR 850, date 20/12/2026'}).json()
    assert r['highlights']=={'amounts':['INR 850'],'dates':['20/12/2026']} and r['explanation'] is None
def test_empty_translation(monkeypatch):
    monkeypatch.delenv('JANSETU_MODEL',raising=False)
    assert client.post('/api/translate',json={'text':'Hello','language':'ml','use_ai':True}).status_code==503
def test_translation_mock(monkeypatch):
    monkeypatch.setenv('JANSETU_MODEL','test');monkeypatch.setattr(ai,'chat',lambda *a:'നമസ്കാരം')
    assert client.post('/api/translate',json={'text':'Hello','language':'ml','use_ai':True}).json()['translation']=='നമസ്കാരം'
def test_rag_mock(monkeypatch):
    monkeypatch.setenv('JANSETU_MODEL','test');monkeypatch.setattr(ai,'grounded',lambda *a:'Visit the official portal.')
    r=client.post('/api/ask',json={'question':'Aadhaar'}).json();assert r['mode']=='rag' and r['answers'][0]['url'].startswith('https://')
def test_emergency_bypass(monkeypatch):
    monkeypatch.setenv('JANSETU_MODEL','test');monkeypatch.setattr(ai,'grounded',lambda *a:pytest.fail('Emergency must bypass model'))
    assert client.post('/api/ask',json={'question':'emergency'}).json()['mode']=='curated_retrieval'
def test_model_failure(monkeypatch):
    monkeypatch.setenv('JANSETU_MODEL','test')
    def fail(*a): raise RuntimeError('offline')
    monkeypatch.setattr(ai,'grounded',fail)
    r=client.post('/api/ask',json={'question':'Aadhaar'}).json();assert r['ai_unavailable'] and r['answers']
def test_semantic_mock(monkeypatch):
    monkeypatch.setenv('JANSETU_EMBED_MODEL','test')
    monkeypatch.setattr(ai,'semantic',lambda q,services,lang:[services[0]])
    assert client.post('/api/ask',json={'question':'how to change my residence'}).json()['retrieval']=='semantic'
def test_cosine():
    assert ai.cosine([1,0],[1,0])==1 and ai.cosine([1,0],[0,1])==0 and ai.cosine([0,0],[1,0])==-1
def test_cross_origin():
    assert client.post('/api/ask',json={'question':'Aadhaar'},headers={'origin':'https://other.invalid'}).status_code==403
