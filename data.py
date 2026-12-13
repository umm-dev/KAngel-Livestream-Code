chap=[];ls=[]
for x in open('show.txt'):
 if not x.strip():continue
 parts=x.strip().split('|')
 if x.startswith('#'):chap.append((len(ls),parts[1],parts[2]));line=0;continue
 line+=1
 em,jp,en=parts[:3];msg=parts[3] if len(parts)>3 else ''
 ls.append((len(chap),line,em,jp,en,msg))
if __name__=='__main__':
 for i,(c,n,e,j,en,ms) in enumerate(ls):print(i,c,n,e,en[:20])
