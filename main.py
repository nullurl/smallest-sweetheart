import json,os,re
F=re.findall;P=r'\w+'
M='happy sad tired anxious angry excited lonely bored'.split()
W='yay wonderful delighted celebrate glad sunshine sorry hug comfort gentle tissues heart rest nap cozy recharge cheer pillow breathe steady safe calm slowly grounded vent unfair fuming rant frustrating steam thrilling buzzing woohoo eager ecstatic hype company together friend beside alone visit game puzzle adventure explore riddle quest'.split()
E=os.environ.get
I=E('MAKEFUN_INPUT_DIR','/input')+'/'
O=E('MAKEFUN_OUTPUT_DIR','/output')+'/'
f=os.listdir(I)[0]
d=json.load(open(I+f))
n,m,h,s=d.values()
t={w.lower() for w in F(P,s) if len(w)>2}
b=[x[6:] for x in h if x[:6]=='user: ' and any(v.lower() in t for v in F(P,x[6:]))]
a=list(dict.fromkeys(v for x in b for v in F(P,x) if v[0].isupper()and v!='I'))
i=M.index(m)*6
r=f"{n}, {W[i]}!"
if a:r+=' '+' '.join(a)+'.'
c=next((x[11:] for x in h[::-1] if x[:11]=='companion: '),'')
if c and [v.lower() for v in F(P,r)]==[v.lower() for v in F(P,c)]:r+=' '+W[i+1]
o=list(dict.fromkeys(v for v in F(P,s) if v[0].isupper()and v!='I'))
open(O+f[:-2]+'out','w').write(json.dumps({'reply':r,'remember':o})+'\n')
