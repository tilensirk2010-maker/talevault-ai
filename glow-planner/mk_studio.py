"""Collects every script from episodes/ into studio.json for the Studio page of the Glow planner.
Run after a new script or a changed plan: python3 glow-planner/mk_studio.py"""
import json,os,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# folder -> title of its YouTube entry in videos.json (None = no day yet, '-' = finished, before the plan starts)
M={'alexander-the-great':'Alexander','birthday-vote-1':'The Birthday Vote, part 1','birthday-vote-2':'The Birthday Vote, part 2','born-in-2010':'Born In 2010','boy-who-cried':'The Boy Who Cried','brother-sells-my-things':'My Little Brother','bus-one-minute-early':None,'crane-down':'The Crane','dad-is-never-asleep':'-','elevator-button':'The Elevator','every-lie-one-inch':'Every Lie: One Inch Shorter','fake-thunderstorm':'5,000 People Pretend To Be A Storm','four-came-out':'Four Came Out','fridge-v2':'The Fridge','giant-egg':'The Giant Egg','goated-alexander-the-great':'Alexander The Great (goated)','goated-charles-ryu':'Charles Ryu','goated-cleopatra':'Cleopatra','goated-cristiano-ronaldo':'Cristiano Ronaldo (goated)','goated-erling-haaland':'Erling Haaland','goated-genghis-khan':'Genghis Khan','goated-lionel-messi':'Lionel Messi','goated-luka-doncic':'Luka Dončić','goated-novak-djokovic':'Novak Djokovic','goated-roger-federer':'Roger Federer','grandma-vs-me':'Grandma vs Me','how-a-rocket-works':'The Rocket','how-many-are-left':'How Many People Are Left?','inside-the-snowman':'Inside One Snowman','last-dragon':'The Last Dragon, Part 1','last-leaf':'The Last Leaf','last-slice':'The Last Slice Of Pizza','last-whistler':'The Last Whistler','lord-blair-video-call':None,'missing-cake':'The Birthday Cake','mom-finds-everything':'-','monster-on-my-street':'The Monster','my-dog-waits':'-','name-earns-a-dollar':'Your Name Earns $1','never-look-back':'You Never Look Back','nobody-can-lie':'In This Town, Nobody Can Lie','nobody-could-stop-dancing':'-','phone-one-percent':'My Phone Has 1%','plane-toy':'The Plane','pov-pompeii':'Pompeii','robot-make-me-rich':'The Robot','secrets-are-balloons':'Every Secret Becomes a Balloon','shadows-tell-the-truth':'Your Shadow Tells Secrets','ship-in-a-bottle':None,'ship-toy':'The Ship','six-steps-scary-house':'The Scary House','sleeping-giant':'The Sleeping Giant','snow-globe-loop':'The Snow Globe','stolen-crown':'Who Stole The Crown?','tall-fence':None,'too-young-to-drive':'Max Verstappen','town-in-a-chimney':'We Live Inside A Chimney (Santa)','toys-wake-up':'Every Toy Wakes Up','train-roof':'The Roof Fight','train-toy':'The Train','twelve-got-on-1':'Twelve Got On, part 1','twelve-got-on-2':'Twelve Got On, part 2','two-dads':'Dad In A Tent, part 1','two-earths':'Two Earths','warm-floor':'The Warm Floor','who-takes-your-socks':'I Left A Camera In My Washing Machine','who-turns-on-the-lights':'Who Turns On The Lights?','wilma-rudolph':'Wilma Rudolph','your-eyes-glow-1':'Your Eyes Glow, part 1','your-eyes-glow-2':'Your Eyes Glow, part 2'}
# the 40 films made in the night of Jan 1 have no day yet
M.update({f:None for f in os.listdir(R+'/episodes') if f not in M and (f.startswith('town-') or f.startswith('goated-') and f!='goated-persons-video-code')})
# days given on Jan 2: folder -> title in the plan
M.update(json.load(open(R+'/glow-planner/folders.json')))
SKIP={'every-huss-lifts-your-house','how-a-fridge-works','thirty-days-toy-shop'} # never uploaded on this channel
yt={}
for day,v in json.load(open(R+'/planner/videos.json')).items():
    for i in v['items']:
        if i['where'].startswith('YouTube'): yt.setdefault(i['title'],(day,i['time']))
def clean(p):
    out=[]
    for l in open(p).read().split('\n'):
        l=l.rstrip()
        if re.match(r'^\[[A-Z0-9 \-]+\]$',l): l=''
        elif l.startswith('#'): continue
        elif re.match(r'^[A-Z]: ',l): l=l[3:]
        elif '|' in l and re.match(r'^[A-Za-z]\w*[ .\d]',l): l=l.split('|',1)[1]
        out.append(l)
    return re.sub(r'\n{3,}','\n\n','\n'.join(out)).replace("the user's yes",'your yes').strip()
S=[];E=R+'/episodes/'
for f in sorted(os.listdir(E)):
    if f in SKIP or f[0]=='_' or not os.path.isdir(E+f): continue
    P=[x for x in ['story.txt','part-1.txt','part-2.txt','part-3.txt','part-4.txt'] if os.path.exists(E+f+'/'+x)]
    if not P: continue
    if f not in M: print('NEW, not in the list, shown without a day:',f)
    t=M.get(f)
    if t and t!='-' and t not in yt: raise SystemExit(f'{f}: "{t}" is not a YouTube title in videos.json')
    n=f.replace('-',' ').capitalize()
    if t is None and f.startswith('town-') and os.path.exists(E+f+'/titles.txt'): n=open(E+f+'/titles.txt').readline().split(' 🏘')[0].strip()
    S.append({'id':f,'n':{'last-dragon':'The Last Dragon, parts 1 to 4'}.get(f,n if t in(None,'-') else t),'d':yt[t][0] if t and t!='-' else ('out' if t=='-' else ''),'t':yt[t][1] if t and t!='-' else '','b':'\n\n'.join(clean(E+f+'/'+x) for x in P)})
S.sort(key=lambda s:s['d'])
json.dump({'scripts':S},open(R+'/glow-planner/studio.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(S),'scripts,',sum(not s['d'] for s in S),'without a day')
