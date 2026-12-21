import json,csv
def ts(s):
    s=float(s); m=int(s//60); return f"{m:02d}:{s-60*m:05.2f}"
def p(t):
    m,s=t.split(':'); return int(m)*60+int(s)
fr=[l.strip().split('|') for l in open('rows.txt') if l.strip()]
P1=[f for f in fr if f[0].startswith('P1')]; P2=[f for f in fr if f[0].startswith('P2')]
def frames(lst,end,a,b):
    out=[]
    for i,f in enumerate(lst):
        s=p(f[2]); e=p(lst[i+1][2]) if i+1<len(lst) else end
        if min(e,b)-max(s,a)>2: out.append(f"{f[0]} {f[4]}")
    return '; '.join(out)
for n in ['Video1_Understanding_NonBIM_and_BIM_Software','Video2_Advanced_BIM_and_Industry_Software']:
    rows=json.load(open(f'out/{n}_rows.json'))
    with open(f'out/{n}_cut_list.csv','w',newline='') as fh:
        w=csv.writer(fh)
        w.writerow(['#','Type','VO clip','Timeline in','Timeline out','Duration (s)','Source file','Source in','Source out','What is said','Existing deck frames covering this'])
        for i,r in enumerate(rows,1):
            ex=''
            if r['type']=='Trainer':
                if 'Part 1' in r['source']: ex=frames(P1,2019,r['src_in'],r['src_out'])
                else: ex=frames(P2,302,r['src_in'],r['src_out'])
            else: ex='NEW frame (voiceover, no trainer on screen)'
            w.writerow([i,r['type'],r['id'],ts(r['tl_in']),ts(r['tl_out']),round(r['tl_out']-r['tl_in'],2),r['source'],
                        ts(r['src_in']) if r['src_in']!='' else '',ts(r['src_out']) if r['src_out']!='' else '',r['what'],ex])
    print(open(f'out/{n}_cut_list.csv').read()[:3000])
