import os,json,re
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f,encoding='utf-8'))
n,m,h,g=d['name'],d['mood'],d['history'],d['message']
s=set(x.lower() for x in W(g) if len(x)>2)
U=[x[6:] for x in h if x[:6]=='user: ']
C=[x[11:] for x in h if x[:11]=='companion: ']
R=[]
for l in U:
 if any(x.lower() in s for x in W(l) if len(x)>2):
  for x in W(l):
   if x[0].isupper() and x!='I' and x not in R:R.append(x)
N=[x for x in W(g) if x[0].isupper() and x!='I']
r='Oh '+n+', '+M[m]+'!'
if R:r+=' I remember '+' and '.join(R)+'.'
if C and ' '.join(map(str.lower,W(r)))==' '.join(map(str.lower,W(C[-1]))):r+=' again'
open('/output/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':N})+'\n')
print('ok')
