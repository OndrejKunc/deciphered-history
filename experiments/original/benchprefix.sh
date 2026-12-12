for n in 435 455; do 
 w=$((n==435?17:18))
 sed -e 's/for(int x=lo;.*jobs.push_back/for(int x=0;x<1;x++)jobs.push_back/' -e "s/{i,x,y,z,a}/{i,$w,19,20,7}/" -e 's/if(r.matches>best||r.matches>N\*\.7)/if(true)/' ff$n.cpp > bench$n.cpp
 g++ -Ofast -march=native -fopenmp bench$n.cpp -o bench$n
 for q in 0 .45 1;do ./bench$n 16 22 1 22 0 1 .001 .68 29 6 $q <tc$n >bout$n$q;done
done
