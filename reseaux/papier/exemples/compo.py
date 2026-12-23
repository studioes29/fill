from pose import *
import os,sys
C,L,S,K='FF8A6B','B8A4FF','E4DBCC','232022'
J={'7':('f7_',['carte1','carte2','carte1','carte2','carte1','carte2'],[L,C,K,S,L,C]),
'12':('f12_',[None,'carte2','feuille1','carte1','feuille1','carte2','carte1','feuille1'],[C,L,K,C,S,L,K,C]),
'14':('g14_',['ann1','ann1','ann1','anp1','anp2','anp3','anp4','anp5','ann0'],[K,L,C,K,L,C,K,L,C]),
'5':('t',[None,'tic1','tic2','tic1','tic2','tic1','tic2','tic1'],[C,L,C,S,K,L,C,K])}
if __name__=='__main__':
    for j in sys.argv[1:]:
        a,P,B=J[j]
        for i,(p,b) in enumerate(zip(P,B)):
            if p and os.path.exists(f'pose_{p}.npz'):imprimer(p,f'{a}{i+1}.png',b,f'l{j}_{i+1}.jpg')
