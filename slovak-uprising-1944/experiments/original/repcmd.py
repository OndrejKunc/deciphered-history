from bothsol import *
import subprocess
def run(g,labels,out):
 with open(out,'w') as stream:subprocess.run(['./newrecover']+labels,input=' '.join(g),text=True,stdout=stream,check=True)
if __name__=='__main__':
 run(open('414').read().split(),['?'*261+B[244:n] for n in (357,364)],'proof414')
 g=open('mzv-1944/long/bern/75211.txt').read().split()
 g.insert(8,g.pop(6))
 run(g,[open('o289n').read().splitlines()[-3],open('rept289b').read().splitlines()[-3]],'proof289')
