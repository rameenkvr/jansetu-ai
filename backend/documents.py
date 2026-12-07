"""Local, bounded text extraction. No persistence or external upload."""
import base64, binascii, io, re, shutil
from PIL import Image
import fitz
import pytesseract
MAX_BYTES=10*1024*1024
LANGS={'en':'eng','hi':'hin+eng','ml':'mal+eng','ta':'tam+eng'}
Image.MAX_IMAGE_PIXELS=20_000_000

def extract(encoded, mime, lang):
    try: raw=base64.b64decode(encoded,validate=True)
    except (ValueError,binascii.Error): raise ValueError('Invalid file encoding')
    if not raw or len(raw)>MAX_BYTES: raise ValueError('File must be between 1 byte and 10 MB')
    if mime=='application/pdf':
        with fitz.open(stream=raw,filetype='pdf') as doc:
            if doc.needs_pass: raise ValueError('Password-protected PDFs are not supported')
            if len(doc)>20: raise ValueError('PDF must contain at most 20 pages')
            text='\n'.join(page.get_text() for page in doc)
        return text[:12000], 'pdf_text'
    if not shutil.which('tesseract'): raise RuntimeError('Install Tesseract OCR and language packs first')
    with Image.open(io.BytesIO(raw)) as image:
        if image.format not in ('PNG','JPEG','WEBP') or image.width*image.height>20_000_000: raise ValueError('Unsupported or oversized image')
        text=pytesseract.image_to_string(image.convert('RGB'),lang=LANGS[lang],timeout=30)
    return text[:12000], 'ocr'

def highlights(text):
    # Literal candidates, never inferred amounts or due dates.
    return {'amounts':list(dict.fromkeys(re.findall(r'(?:₹|\bRs\.?\s*|\bINR\s*)\s*\d(?:[\d,]*\d)?(?:\.\d{1,2})?',text,re.I)))[:10], 'dates':list(dict.fromkeys(re.findall(r'\b\d{1,2}[-/.]\d{1,2}[-/.]\d{2,4}\b|\b\d{4}-\d{2}-\d{2}\b',text)))[:10]}
