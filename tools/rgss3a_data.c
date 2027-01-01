#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <sys/stat.h>
typedef struct{char*name;uint32_t off,size,fkey;} E;
static uint32_t rd32(FILE*f){uint32_t v; if(fread(&v,4,1,f)!=1){fprintf(stderr,"eof\n");exit(1);} return v;}
static void mkdirs(const char*p){char b[1024]; snprintf(b,sizeof b,"%s",p); for(char*q=b+1;*q;q++){ if(*q=='/'){*q=0;mkdir(b,0755);*q='/';}} }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); if(!f){perror("open");return 1;}
  char hdr[8]; if(fread(hdr,1,8,f)!=8){return 1;} if(memcmp(hdr,"RGSSAD\0",7)||hdr[7]!=3){fprintf(stderr,"bad hdr\n");return 1;}
  uint32_t key=rd32(f); key=key*9u+3u;
  const char*out=argv[2];
  E*ents=NULL; int n=0,cap=0;
  for(;;){
    uint32_t off=rd32(f)^key, size=rd32(f)^key, fkey=rd32(f)^key, nlen=rd32(f)^key;
    if(off==0) break;
    char*name=malloc(nlen+1); if(fread(name,1,nlen,f)!=nlen){return 1;} name[nlen]=0;
    uint8_t kb[4]={key&0xff,(key>>8)&0xff,(key>>16)&0xff,(key>>24)&0xff};
    for(uint32_t i=0;i<nlen;i++) name[i]^=kb[i%4];
    if(n==cap){cap=cap?cap*2:64; ents=realloc(ents,cap*sizeof(E));}
    ents[n++]=(E){name,off,size,fkey};
  }
  int ex=0;
  for(int j=0;j<n;j++){
    char*name=ents[j].name;
    if(!(strstr(name,".rvdata2")||strcmp(name,"Game.ini")==0||strstr(name,"Read_me")||strstr(name,"攻略提示")||strstr(name,"资源说明")||strstr(name,"注意"))) continue;
    char path[1024]; snprintf(path,sizeof path,"%s/%s",out,name); for(char*q=path;*q;q++) if(*q=='\\') *q='/';
    mkdirs(path);
    uint8_t*buf=malloc(ents[j].size); fseek(f,ents[j].off,SEEK_SET); if(fread(buf,1,ents[j].size,f)!=ents[j].size){fprintf(stderr,"read fail %s\n",name);return 1;}
    uint32_t k=ents[j].fkey;
    for(uint32_t i=0;i<ents[j].size;i++){ if(i&&i%4==0) k=k*7u+3u; buf[i]^=(k>>((i%4)*8))&0xff; }
    FILE*o=fopen(path,"wb"); if(!o){perror(path);return 1;} fwrite(buf,1,ents[j].size,o); fclose(o); free(buf); ex++;
  }
  fprintf(stderr,"done %d of %d\n",ex,n);
  return 0;
}
