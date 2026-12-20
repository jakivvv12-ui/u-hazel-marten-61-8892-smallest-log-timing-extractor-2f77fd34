import os,re
e=os.getenv;i=e('MAKEFUN_INPUT_DIR','/input');o=e('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0]
os.makedirs(o,exist_ok=True)
open(f'{o}/{f[:-3]}.out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(f'{i}/{f}','rb').read())))))
