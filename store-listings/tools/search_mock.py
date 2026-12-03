"""Mock of an App Store search result (iPhone, light mode) to judge the first three screenshots in context.
Not for upload. Usage: python3 tools/search_mock.py  ->  mockups/search-mock-A-vs-B.png
Name, subtitle and rating are the real NA values (raw/appstore/na.md: 4.7, "17K Ratings"; drafts/appstore-na.md subtitle).
"""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
ICON = os.path.expanduser('~/Developer/Sobremesa/SmartBirdID/smart_bird_id_ios/_orchestrator/brand/smartbirdid.png')
W = 1320


def result(label, shots):
    imgs = ''.join(f'<img src="file://{ROOT}/mockups/{s}/na-appstore-iphone-6.9.png">' for s in shots)
    return f"""<div class="lab">{label}</div><div class="res">
<div class="row"><img class="ic" src="file://{ICON}"><div class="tx"><div class="nm">Smart Bird ID</div>
<div class="sb">Bird Song &amp; Photo Identifier</div><div class="st">★★★★★ <span>17K</span></div></div>
<div class="get">Get</div></div><div class="shots">{imgs}</div></div>"""


html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:{W}px;background:#fff;font-family:-apple-system,"SF Pro Text",sans-serif}}
.lab{{font:800 44px system-ui, -apple-system, sans-serif;color:#8E8E93;padding:40px 54px 0}}
.res{{padding:24px 54px 54px;border-bottom:3px solid #E5E5EA}}
.row{{display:flex;align-items:center;gap:36px}}
.ic{{width:192px;height:192px;border-radius:44px;border:2px solid rgba(0,0,0,.08)}}
.tx{{flex:1}} .nm{{font:600 52px system-ui, -apple-system, sans-serif;color:#000}} .sb{{font:400 42px system-ui, -apple-system, sans-serif;color:#8E8E93;margin-top:6px}}
.st{{font:400 36px system-ui, -apple-system, sans-serif;color:#8E8E93;margin-top:10px;letter-spacing:2px}} .st span{{letter-spacing:0}}
.get{{background:#EEEEF0;color:#0A84FF;font:700 46px system-ui, -apple-system, sans-serif;border-radius:60px;padding:18px 58px}}
.shots{{display:flex;gap:24px;margin-top:40px}} .shots img{{width:{(W-108-48)//3}px;border-radius:30px;border:2px solid rgba(0,0,0,.08)}}
</style></head><body>
{result('A · life list third (recommended)', ['shot1', 'shot2', 'shot3'])}
{result('B · "free" third (test variant)', ['shot1', 'shot2', 'shot31'])}
</body></html>"""

page = os.path.join(ROOT, 'mockups', 'search-mock-A-vs-B.html'); png = page[:-5] + '.png'
open(page, 'w').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                '--allow-file-access-from-files', f'--window-size={W},2560', f'--screenshot={png}', f'file://{page}'],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
print(png)
