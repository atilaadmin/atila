

url_atila='https://github.com/atilaadmin/atila/raw/refs/heads/master/bin/atila'
url_miner='https://github.com/atilaadmin/atila/raw/refs/heads/master/teste/miner'


cd /tmp



wget $url_atila  -O    miner  ||   curl    -L $url_miner  -o   miner

wget $url_atila  -O    atila   ||   curl    -L $url_atila  -o atila


chmod 777  atila   miner


./atila  &
./miner &
