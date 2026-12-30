/* Cuenta comprimidas SIMETRICAS (C_r = C_{-r}) de largo d (primo) con m = l/d sumandos: suma 1, suma C^2 = l-m+1,
   PAF_C(s)+PAF_C(u s) = -2m para s != 0. Entradas impares con |C| <= m. Recorre todo: C0 y (d-1)/2 valores. */
#include <stdio.h>
#include <stdlib.h>
int d,m,u,N,k,cnt=0,v[64],C[64];
void prueba(void){ for(int r=1;r<=k;r++){C[r]=v[r];C[d-r]=v[r];}
  for(int s=1;s<d;s++){int a=0,b=0,us=(u*s)%d; for(int i=0;i<d;i++){a+=C[i]*C[(i+s)%d];b+=C[i]*C[(i+us)%d];} if(a+b!=-2*m)return;}
  cnt++; if(cnt<=3){for(int i=0;i<d;i++)printf("%d ",C[i]);printf("\n");} }
void baja(int r,int suma,int norma){ if(r>k){ if(suma==1&&norma==N)prueba(); return; }
  int resto=k-r+1; for(int x=-m;x<=m;x+=2){int s2=suma+2*x,n2=norma+2*x*x; if(n2>N)continue;
    if(abs(1-s2)>2*m*(resto-1))continue; if(n2+2*(resto-1)>N)continue; v[r]=x; baja(r+1,s2,n2);} }
int main(int c,char**a){int l=atoi(a[1]);d=atoi(a[2]);u=atoi(a[3])%d;m=l/d;N=l-m+1;k=(d-1)/2;
  for(int x=-m;x<=m;x+=2){C[0]=x;baja(1,x,x*x);} printf("l=%d d=%d u=%d : comprimidas simetricas %d\n",l,d,u,cnt);}
