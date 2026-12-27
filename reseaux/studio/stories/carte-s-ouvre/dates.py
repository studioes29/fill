import re
D=[('25','septembre 2027','26','septembre 2026','2027-09-25'),('13','octobre 2027','14','octobre 2026',''),('6','novembre 2027','7','novembre 2026',''),('24','novembre 2027','25','novembre 2026',''),('18','décembre 2027','19','décembre 2026',''),('22','janvier 2028','23','janvier 2027',''),('9','février 2028','10','février 2027',''),('26','février 2028','27','février 2027',''),('18','mars 2028','20','mars 2027',''),('5','avril 2028','7','avril 2027',''),('29','avril 2028','24','avril 2027',''),('20','mai 2028','22','mai 2027','')]
def corrige(s):
    for a,m,b,n,_ in D:s=s.replace(f"'{a}','{m}'",f"'{b}','{n}'").replace(f"{a} {m}",f"{b} {n}")
    return s.replace('2027/2028','2026/2027')
import sys
for f in sys.argv[1:]:
    s=open(f).read();t=corrige(s);open(f,'w').write(t);print(f,s!=t,re.findall(r'2028',t)[:5],len(re.findall('2027',t)))
