/* TK-2476. Recorre TODAS las filas a de largo l fijas por <h> (2^orbitas) con suma 1 y cuenta las que dan par enlazado con u.
   Uso: directo l h u [u2 ...]. Sin tablas: memoria minima. */
#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){int l=atoi(v[1]),h=atoi(v[2]);int o[512],tam[64],n=0;for(int i=0;i<l;i++)o[i]=-1;
 for(int i=0;i<l;i++)if(o[i]<0){int x=i;tam[n]=0;while(o[x]<0){o[x]=n;tam[n]++;x=x*h%l;}n++;}
 if(n>32){printf("demasiadas orbitas %d\n",n);return 1;}
 long bal=0,sol[8]={0};int a[512];
 for(unsigned long m=0;m<(1ul<<n);m++){int s=0;for(int j=0;j<n;j++)s+=(m>>j&1)?tam[j]:-tam[j];if(s!=1)continue;bal++;
  for(int i=0;i<l;i++)a[i]=(m>>o[i]&1)?1:-1;
  for(int q=3;q<c;q++){int u=atoi(v[q]),ok=1;for(int t=1;t<l&&ok;t++){int p=0,w=u*t%l;for(int i=0;i<l;i++)p+=a[i]*(a[(i+t)%l]+a[(i+w)%l]);if(p!=-2)ok=0;}sol[q-3]+=ok;}}
 printf("l=%d h=%d orbitas=%d filas=%lu con suma 1=%ld",l,h,n,1ul<<n,bal);for(int q=3;q<c;q++)printf(" | u=%s soluciones %ld",v[q],sol[q-3]);puts("");}
