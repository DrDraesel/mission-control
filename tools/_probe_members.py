import json, sys
d = json.load(open('research/daily/seen-repos.json'))['repos']
keys = list(d.keys())
def find(n):
    return [k for k in keys if n.lower() in k.lower()]
terms = sys.argv[1:] or ['svg','three','model-viewer','react-three','babylon','playcanvas','spline','satori','remotion','aframe','pixi','phaser','lottie','rive','gsap','vivus','bodymovin','dotlottie','thorvg','libpag','talking-head','sadtalker','wav2lip','musetalk','heygen','digital-human','echarts','d3','chart','rough','tldraw','carousel','thumbnail','og-image','banner','poster','canva','penpot','figma','plasmic','opentempl','opendesign','doory','avatar']
for n in terms:
    r = find(n)
    print(f"{n:16s} -> {len(r)}: {r[:6]}")
