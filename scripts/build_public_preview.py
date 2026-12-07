"""Build a static, guide-only preview from the local app without a Python API."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def build():
    html = (ROOT / 'frontend/index.html').read_text(encoding='utf-8')
    corpus = json.loads((ROOT / 'knowledge_base/services.json').read_text(encoding='utf-8'))

    def replace(old, new):
        nonlocal html
        if html.count(old) != 1:
            raise ValueError(f'Preview template changed: {old[:75]}')
        html = html.replace(old, new, 1)

    # Public preview is a read-only guide tool: no forms transmitting personal data.
    replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'unsafe-inline\'; style-src \'unsafe-inline\'; img-src data:; connect-src \'none\'; form-action \'none\'; base-uri \'none\'">')
    replace('const cats=[[\'scan\',\'scan\'],[\'public\',\'land\'],[\'translate\',\'lang\'],', "const cats=[['public','land'],")
    replace("const navs=['home','ask','scan','services','settings']", "const navs=['home','ask','services','settings']")
    replace("[...navs,'translate','help','about',", "[...navs,'help','about',")
    start = html.index("else if(p==='scan'||p==='translate')")
    end = html.index("else if(p==='services'||", start)
    html = html[:start] + html[end:]
    replace('<button type="button" class="voicebutton" data-voice-start aria-label="${esc(t(\'speak\'))}" title="${esc(t(\'speak\'))}">${icon(\'mic\')}</button>', '')
    replace('<button type="button" data-dictate>${icon(\'mic\')} ${esc(t(\'speak\'))}</button>', '')
    replace("v1.0.0 · Local release candidate", "v1.0.0 · Public guide preview")
    replace("const r=await fetch('/api/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:q,language:selected}),signal:AbortSignal.timeout(125000)});if(!r.ok)throw Error('API');const data=await r.json();", "const data=previewAsk(q,selected);")
    # Remove the backend-only functions and their unreachable handlers entirely.
    start = html.index('async function apiPost(')
    end = html.index('function go(p)', start)
    html = html[:start] + html[end:]
    replace("if(b.hasAttribute('data-extract')){extractFile(b);return}if(b.hasAttribute('data-process')){processDocument(b);return}", '')
    replace("const voices=speechSynthesis.getVoices(),voice=", "const voices=speechSynthesis.getVoices().filter(v=>v.localService),voice=")
    # Replace wording in every locale. Preview queries are handled entirely in-browser.
    labels = {
        'en': {'notice':'Public guide preview · No live AI or uploads','intro':'Find essential services and learn everyday digital tasks in your own language.','askIntro':'Search ten source-linked guides locally. No live AI answers. Use service names or keywords.','privacy':'Do not enter private information. Guide searches run in your browser.','aboutIntro':'Independent educational preview. Document tools, translation and generative AI require the downloadable local application.'},
        'hi': {'notice':'सार्वजनिक मार्गदर्शिका · लाइव AI या अपलोड नहीं','intro':'अपनी भाषा में आवश्यक सेवाएँ और डिजिटल कार्य समझें।','askIntro':'दस स्रोत आधारित मार्गदर्शिकाएँ खोजें। लाइव AI उत्तर नहीं। सेवा का नाम लिखें।','privacy':'निजी जानकारी न लिखें। खोज आपके ब्राउज़र में होती है।','aboutIntro':'स्वतंत्र शैक्षिक पूर्वावलोकन। दस्तावेज़, अनुवाद और AI के लिए स्थानीय ऐप आवश्यक है।'},
        'ml': {'notice':'പൊതു ഗൈഡ് പ്രിവ്യൂ · തത്സമയ AI അല്ല, അപ്‌ലോഡ് ഇല്ല','intro':'സ്വന്തം ഭാഷയിൽ അവശ്യ സേവനങ്ങളും ഡിജിറ്റൽ കാര്യങ്ങളും മനസ്സിലാക്കുക.','askIntro':'ഉറവിടമുള്ള പത്ത് ഗൈഡുകളിൽ തിരയുക. തത്സമയ AI മറുപടി ഇല്ല. സേവനത്തിന്റെ പേര് നൽകുക.','privacy':'സ്വകാര്യ വിവരങ്ങൾ നൽകരുത്. തിരച്ചിൽ ബ്രൗസറിൽ നടക്കുന്നു.','aboutIntro':'സ്വതന്ത്ര പഠന പ്രിവ്യൂ. രേഖകൾ, വിവർത്തനം, AI എന്നിവയ്ക്ക് ലോക്കൽ ആപ്പ് ആവശ്യമാണ്.'},
        'ta': {'notice':'பொது வழிகாட்டி முன்னோட்டம் · நேரடி AI அல்லது பதிவேற்றம் இல்லை','intro':'உங்கள் மொழியில் அத்தியாவசிய சேவைகளையும் டிஜிட்டல் செயல்களையும் அறியுங்கள்.','askIntro':'ஆதாரங்களுடன் பத்து வழிகாட்டிகளில் தேடுங்கள். நேரடி AI பதில் இல்லை. சேவை பெயரை உள்ளிடவும்.','privacy':'தனிப்பட்ட தகவல்களை உள்ளிட வேண்டாம். தேடல் உலாவியில் நடைபெறுகிறது.','aboutIntro':'சுயாதீன கல்வி முன்னோட்டம். ஆவணம், மொழிபெயர்ப்பு, AI ஆகியவற்றுக்கு உள்ளூர் செயலி தேவை.'},
    }
    payload = json.dumps(corpus, ensure_ascii=False).replace('<', '\\u003c')
    overrides = json.dumps(labels, ensure_ascii=False).replace('<', '\\u003c')
    js = r'''
const previewCorpus=__CORPUS__;
const previewLabels=__LABELS__;
for(const [language,words] of Object.entries(previewLabels))Object.assign(copy[language],words);
function previewAsk(question,language){
  const norm=s=>String(s).normalize('NFKC').toLowerCase().trim().replace(/\s+/g,' ');
  const q=norm(question), hits=[];
  if(!q)return {answers:[],ai_answer:null};
  for(const item of previewCorpus){
    const scores=item.keywords.filter(term=>{
      const k=norm(term);
      if(!/^[\x00-\x7f]+$/.test(k))return q.includes(k);
      const safe=k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
      return new RegExp('(^|[^a-z0-9])'+safe+'(?![a-z0-9])').test(q);
    }).map(term=>term.length);
    if(scores.length)hits.push({item,priority:['emergency','fraud'].includes(item.id)?1:0,score:Math.max(...scores)});
  }
  hits.sort((a,b)=>b.priority-a.priority||b.score-a.score);
  return {ai_answer:null,answers:hits.slice(0,3).map(({item})=>({id:item.id,source:item.source,url:item.url,jurisdiction:item.jurisdiction,source_checked:item.source_checked,title:item.answers[language][0],body:item.answers[language][1]}))};
}
'''.replace('__CORPUS__',payload).replace('__LABELS__',overrides)
    replace('const locales={', js+'\nconst locales={')
    # Do not retain dead remote request code or permit backend-only routes.
    if 'fetch(' in html or 'type="file"' in html:
        raise ValueError('Public preview contains a remote request or upload control')
    return html


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'public-preview'
    out.mkdir(parents=True, exist_ok=True)
    (out / 'index.html').write_text(build(), encoding='utf-8')
    (out / '.nojekyll').touch()
    print(f'Public guide preview built: {out}')
