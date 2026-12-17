"""Rebuild the Astreline budget tables and graph with standard Python 3.10+."""
from pathlib import Path
import math, re, csv

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'docs'
FX = 1.0704
RATES = (8, 10, .40, 40)  # regular input, cache write, cache read, output
# input per call, output multiplier, PNGs per review, reused prefix, extra task multiplier
SCENARIOS = [(6000, 1.2, 10, .85, .6), (12000, 1.7, 5, .75, 1), (24000, 2.5, 3, .45, 1.6)]
# PNG count frozen from each local Etudes directory on 17 Dec 2026.
RUNS = [('V1','V1',16),('Orbit','Travelling',2),('V2','V2',50),('V3','V3',82),('V4','V4',31),('V5','V5',32)]
PROMPTS = [
 ('V1',.10,'Match the illustration and add glow'),
 ('V1',.05,'Repeat the brief with SVG & 3D Design'),
 ('V1',.85,'Restart with an empty model and a custom face'),
 ('Orbit',1,'Move the camera and animate the light effects'),
 ('V2',.05,'Plan a more detailed rigged asset'),
 ('V2',.70,'Use the three sheets and defer clothing'),
 ('V2',.25,'Allow a complete restart if needed'),
 ('V3',1,'Focus on the head, floating ear and topology'),
 ('V4',1,'Add the costume and render'),
 ('V5',.80,'Animate the hands and staff'),
 ('V5',.20,'Allow two to three seconds for each shot')]
# Extras use hypothetical call and output allowances.
EXTRAS = [
 ('V2','Check whether the plugin was used',1,250),
 ('GitHub','Prepare comparisons, prompts and repository files',10,13000),
 ('GitHub','Create the public repository and publish',6,3000),
 ('GitHub','Switch the documentation to English',4,5500),
 ('V5','Convert the animation to a GIF',2,800),
 ('V5','Export a 1080p GIF',2,700),
 ('V5','Render and encode the wireframe GIF',6,5000),
 ('GitHub','Expand the journal and render the mesh atlas',18,20500),
 ('GitHub','Confirm publication permissions',1,200),
 ('GitHub','Review local Git layout and test coverage',3,1500),
 ('GitHub','Set up local Git and document the experiments',8,6500),
 ('GitHub','Estimate token use and API cost',6,5000)]

def budget(calls,out,sc):
    size,_,_,hit,_=sc
    reads=round(size*(calls-1)*hit)
    writes=round(size*hit) if calls>1 else 0
    return (size*calls-reads-writes,writes,reads,round(out))

def cost(t):
    return sum(x*r for x,r in zip(t,RATES))/1e6

def total(series):
    return [tuple(map(sum,zip(*x))) for x in zip(*series)]

def line(name,series):
    lo,t,hi=series
    return f'| {name} | {sum(t[:3]):,} | {t[2]:,} | {t[3]:,} | **{sum(t):,}** | {cost(t):.2f} | **{cost(t)/FX:.2f}** | {cost(lo)/FX:.2f}–{cost(hi)/FX:.2f} |'

def chart(data):
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1150" height="495" viewBox="0 0 1150 495"><rect width="1150" height="495" fill="#17212a"/><g font-family="Arial,sans-serif" fill="#f3f6f7">']
    def label(x,y,s,sz=20):
        svg.append(f'<text x="{x}" y="{y}" font-size="{sz}">{s}</text>')
    label(30,46,'Astreline  /  Estimated production budget',30)
    label(135,99,'Tokens · central scenario',22)
    label(655,99,'API equivalent · EUR',22)
    for i,(name,series) in enumerate(data.items()):
        y=128+55*i
        label(30,y+22,name)
        for x,val,cap,color,s in [(135,sum(series[1]),max(sum(z[1]) for z in data.values()),'#64bdab',f'{sum(series[1]):,}'),(655,cost(series[1]),max(cost(z[1]) for z in data.values()),'#e6b778',f'€{cost(series[1])/FX:.2f}')]:
            width=335*val/cap
            svg.append(f'<rect x="{x}" y="{y}" width="{width:.2f}" height="28" fill="{color}" rx="4"/>')
            label(round(x+width)+10,y+22,s)
    label(30,476,'Each column starts at zero and uses its own scale. Estimates exclude post-production and publishing.',17)
    (DOC/'images'/'iterations'/'api-budget.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n',encoding='utf-8')

def main():
    data,rows,evidence={},[],[]
    for run,folder,png in RUNS:
        files=sorted((ROOT/'Projets'/'Astreline'/folder).rglob('*.py'))
        units=sum(len(re.findall(r'[A-Za-z_]{1,6}|[0-9]{1,3}|[^\sA-Za-z_0-9]',f.read_text(encoding='utf-8-sig'))) for f in files)
        data[run]=[]
        for i,sc in enumerate(SCENARIOS):
            out=round(units*sc[1])+500
            calls=math.ceil(out/2000)+math.ceil(png/sc[2])
            data[run].append(budget(calls,out,sc))
            if i==1:
                evidence.append((run,len(files),units,png,calls))
        a=0
        for group,share,label in PROMPTS:
            if group!=run:
                continue
            b=a+share
            split=[tuple(round(x*b)-round(x*a) for x in t) for t in data[run]]
            rows.append(('Production',run,label,share,split))
            a=b
        assert abs(a-1)<1e-8
    for run,label,calls,out in EXTRAS:
        rows.append(('Additional',run,label,None,[budget(max(1,round(calls*s[4])),round(out*s[4]),s) for s in SCENARIOS]))
    prod=total(list(data.values()))
    extras=total([r[-1] for r in rows if r[0]=='Additional'])
    combined=total([prod,extras])
    assert total([r[-1] for r in rows])==combined
    chart(data)
    with (DOC/'api-budget.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['scope','stage','request','allocation','scenario','regular_input','cache_write','cache_read','output','total_tokens','USD','EUR'])
        for scope,run,prompt,share,est in rows:
            for sc,t in zip(['low','central','high'],est):
                w.writerow([scope,run,prompt,share or '',sc,*t,sum(t),round(cost(t),6),round(cost(t)/FX,6)])
    lines=[f'The six production stages total **{sum(prod[1]):,} modeled tokens** and **€{cost(prod[1])/FX:.2f}** in the central scenario. Including follow-ups brings the estimate to **€{cost(combined[1])/FX:.2f}**.',
    '## Production by version',
    '![Estimated tokens and EUR cost by stage](images/iterations/api-budget.svg)',
    'Input includes cache writes and reads. The cached column shows reads already included in input. The final column shows the low and high scenarios.']
    header='| Stage | Input | Cached | Output | Total tokens | USD | EUR | EUR range |\n| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |'
    lines.append('\n'.join([header]+[line(f'[{name}](Journal.md#{name.lower()})',series) for name,series in data.items()]+[line('**Production**',prod),line('Follow-ups',extras),line('**Combined**',combined)]))
    lines+=['## By request','The production rows distribute each version’s budget over messages that led to a shared result. The shares are subjective. In particular, permission to restart and the timing note may have arrived during work already underway. Their actual individual costs cannot be isolated. Use stage totals for comparisons.']
    for scope in ['Production','Additional']:
        tab=['| Stage | Request, condensed in English | Share | Tokens | USD | EUR | EUR range |','| --- | --- | ---: | ---: | ---: | ---: | ---: |']
        if scope=='Additional':
            lines+=['### Follow-ups and publication','Separate allowances cover short questions, GIFs, repository work and this analysis. The two color GIF requests come from the related export session. These budgets have lower evidential support. Each allowance appears once.']
        for typ,run,label,share,(lo,t,hi) in rows:
            if typ!=scope:
                continue
            pct=f'{share:.0%}' if share else '—'
            tab.append(f'| {run} | {label} | {pct} | {sum(t):,} | {cost(t):.2f} | {cost(t)/FX:.2f} | {cost(lo)/FX:.2f}–{cost(hi)/FX:.2f} |')
        lines.append('\n'.join(tab))
    lines+=['## Evidence and assumptions','\n'.join(['| Stage | Published Python files | Code units | Local study PNGs | Assumed calls, central |','| --- | ---: | ---: | ---: | ---: |']+['| '+' | '.join(map(str,row))+' |' for row in evidence])]
    path=DOC/'Costs.md'
    start,end=path.read_text(encoding='utf-8-sig').split('<!-- budget -->')[::2]
    path.write_text(start+'<!-- budget -->\n\n'+'\n\n'.join(lines)+'\n\n<!-- budget -->'+end,encoding='utf-8')
    print(line('Production',prod),line('Additional',extras),line('Combined',combined),sep='\n')

if __name__=='__main__':
    main()
