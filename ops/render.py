import sys,json,urllib.parse,os,shutil
from playwright.sync_api import sync_playwright
cfg=json.load(open(sys.argv[1]));out=sys.argv[2];dur=float(cfg['dur']);fps=30
d='frames_'+out;shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':720,'height':1280})
    pg.goto('file:///home/claude/tsm-yt/short.html#'+urllib.parse.quote(json.dumps(cfg)));pg.wait_for_timeout(600)
    for i in range(int(dur*fps)):
        pg.evaluate(f'setT({i/fps})');pg.screenshot(path=f'{d}/{i:05d}.jpg',type='jpeg',quality=88)
    b.close()
