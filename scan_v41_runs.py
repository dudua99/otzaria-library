import sqlite3,re,glob,os,sys,json
root=sys.argv[1]
c=sqlite3.connect('/home/user/v41/seforim.db')
books=c.execute("select id,title from book where title like 'חברותא על %' and sourceId=6").fetchall()
H=re.compile(r'<h[1-6][ >]',re.I)
tot=dict(runs=0,lines=0,skip_runs=0,skip_lines=0,multi_skip=0,hd=0)
out=[]
for bid,title in sorted(books,key=lambda x:x[1]):
    fs=glob.glob(f'{root}/**/{title}.txt',recursive=True)
    fs=[f for f in fs if 'ביאור חברותא' in f]
    if len(fs)!=1: print('NOFILE',title,fs); continue
    L=open(fs[0],encoding='utf-8').read().split('\n')
    tgt={}
    for li,t in c.execute("""select h.lineIndex, l.targetLineId from link l join line h on h.id=l.targetLineId where 0""" ): pass
    rows=c.execute("""select h.lineIndex, b.lineIndex, b.bookId from link l join line h on h.id=l.targetLineId join line b on b.id=l.sourceLineId
       join book bb on bb.id=l.sourceBookId where l.targetBookId=? and bb.sourceId=1 and l.connectionTypeId=1""",(bid,)).fetchall()
    rows+=c.execute("""select h.lineIndex, b.lineIndex, b.bookId from link l join line h on h.id=l.sourceLineId join line b on b.id=l.targetLineId
       join book bb on bb.id=l.targetBookId where l.sourceBookId=? and bb.sourceId=1 and l.connectionTypeId=1""",(bid,)).fetchall()
    for h,b,bk in rows: tgt.setdefault(h,set()).add((bk,b))
    n=len(L); i=0; s=dict(runs=0,lines=0,skip_runs=0,skip_lines=0,multi_skip=0,hd=0)
    linked=sorted(tgt)
    for a,bnext in zip(linked,linked[1:]):
        if bnext-a<=1: continue
        gap=list(range(a+1,bnext))
        content=[g for g in gap if L[g].strip() and not H.search(L[g])]
        hd=len(gap)-len(content)
        if not content: continue
        if tgt[a]==tgt[bnext]:
            if len(tgt[a])>1: s['multi_skip']+=1
            s['runs']+=1; s['lines']+=len(content); s['hd']+=hd
        else:
            s['skip_runs']+=1; s['skip_lines']+=len(content)
    out.append((title,bid,len(L),s))
    for k in tot: tot[k]+=s[k]
for t,bid,n,s in out: print(t,bid,n,json.dumps(s))
print('TOTAL',json.dumps(tot))
