from scripts.build_public_preview import build
import shutil
import subprocess


def test_preview_has_no_upload_or_fetch():
    html = build()
    assert 'Public guide preview · No live AI or uploads' in html
    assert 'type="file"' not in html
    assert 'fetch(' not in html
    assert "connect-src 'none'" in html


def test_preview_javascript_and_retrieval(tmp_path):
    import pytest
    node = shutil.which('node')
    if not node:
        pytest.skip('Node.js required for preview script checks')
    js = build().split('<script>', 1)[1].split('</script>', 1)[0]
    script = tmp_path / 'preview.js'
    script.write_text(js, encoding='utf-8')
    subprocess.run([node, '--check', str(script)], check=True)
    code = js[js.index('const previewCorpus='):js.index('const locales=')]
    script.write_text('const copy={en:{},hi:{},ml:{},ta:{}};\n' + code + '''
const assert=require('node:assert/strict');
for (const [q,lang] of [['aadhaar','en'],['आधार','hi'],['ആധാർ','ml'],['ஆதார்','ta']]) {
    const r=previewAsk(q,lang);assert(r.answers.length>0,q);assert(r.answers[0].url.startsWith('https://'));assert.equal(r.ai_answer,null);
}
assert.equal(previewAsk('zzzz unrelated foo','en').answers.length,0);
''', encoding='utf-8')
    subprocess.run([node, str(script)], check=True)
