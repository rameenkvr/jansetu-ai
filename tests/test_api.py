from fastapi.testclient import TestClient
from backend.main import app, SERVICES
client = TestClient(app)
def ask(q, lang='en'):
    return client.post('/api/ask',json={'question':q,'language':lang})
def test_health():
    assert client.get('/api/health').json()['entries']==10
    assert not client.get('/api/health').json()['llm_enabled']
def test_frontend():
    assert 'JanSetu AI' in client.get('/').text
    assert "fetch('/api/ask'" in client.get('/').text
def test_sources():
    for item in SERVICES:
        assert item['url'].startswith('https://') and item['source_checked'] in ('2026-12-07','2026-12-08')
        assert set(item['answers'])=={'en','hi','ml','ta'}
def test_english():
    assert ask('How to update Aadhaar address?').json()['answers'][0]['id']=='aadhaar'
def test_hindi():
    a=ask('जीवन प्रमाण कैसे लें','hi').json()['answers'][0]
    assert a['id']=='life' and 'पेंशन' in a['body']
def test_malayalam():
    assert ask('ആധാർ എങ്ങനെ മാറ്റാം','ml').json()['answers'][0]['id']=='aadhaar'
def test_tamil():
    assert ask('டிஜிலாக்கர் எப்படி பயன்படுத்துவது','ta').json()['answers'][0]['id']=='digilocker'
def test_unknown():
    assert ask('What is quantum entanglement?').json()['status']=='no_match'
def test_empty():
    assert ask('   ').status_code==422
    assert ask('').status_code==422
def test_invalid_language():
    assert ask('Aadhaar','xx').status_code==422
def test_length():
    assert ask('x'*1001).status_code==422
def test_emergency_priority():
    assert ask('emergency and aadhaar').json()['answers'][0]['id']=='emergency'
def test_fraud():
    assert '1930' in ask('financial fraud').json()['answers'][0]['body']
def test_no_substring():
    assert ask('scampi').json()['status']=='no_match'
