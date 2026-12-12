from pathlib import Path
for n in [95,105,120,240,435,455]:
 header=Path(f"base{n}.hpp").read_text()
 header=header.replace("struct alignas", "thread_local F proportional[L];\nstruct alignas").replace('u+=d[l]*x.d[l]', 'u+=d[l]*x.d[l]*proportional[l]')
 Path(f"ff{n}.hpp").write_text(header)
 src=Path('solve95.cpp').read_text().replace('base95.hpp',f'ff{n}.hpp').replace('r.matches>89','r.matches>N*.7')
 src=src.replace('Layer l[3];', '''F sm[L]={};
 for(char a:ct)sm[a-'a']++;
 for(char a:pt)if(a!='?')sm[a-'a']++;
 for(int i=0;i<L;i++)proportional[i]=powf(.05*(2*N+2.6)/(sm[i]+.1),fpower);
 Layer l[3];''').replace('struct Result','float fpower;\nstruct Result').replace('vector<pair<string,string>> cases','fpower=atof(argv[11]);vector<pair<string,string>> cases')
 Path(f'ff{n}.cpp').write_text(src)
