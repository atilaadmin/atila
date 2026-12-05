import os
import re
import stat
import subprocess

import requests

URL_SCAN = 'https://github.com/atilaadmin/atila/raw/refs/heads/master/scan/scan'
SCAN_PATH = '/tmp/scan'

PORTS = [
'8080', 
'3000', 
'8000', 
'20128', 
'8000', 
'8787', 
'7860', 
'10000', 
'8983', 
'8081',
]


def baixar_scan():
    print('scan not found, baixando...')
    r = requests.get(URL_SCAN, timeout=10)
    r.raise_for_status()
    with open(SCAN_PATH, 'wb') as f:
        f.write(r.content)


def garantir_executavel():
    st = os.stat(SCAN_PATH)
    # Se nao tem permissao de execucao, adiciona
    if not (st.st_mode & stat.S_IXUSR):
        os.chmod(SCAN_PATH, 0o755)
        print('chmod 755 aplicado')


def rodar_scan(porta):
    try:
        ret = subprocess.run(
            [SCAN_PATH, '-port', porta],
            capture_output=True,
            text=True,
            timeout=30,
        )
    except FileNotFoundError:
        return None, 'arquivo nao encontrado'
    except PermissionError:
        return None, 'permission denied'
    except subprocess.TimeoutExpired:
        return None, 'timeout'

    return ret.returncode, ret.stdout + ret.stderr


def execute_scan():
    if not os.path.exists(SCAN_PATH):
        baixar_scan()
    else:
        print('scan dow ok')

    garantir_executavel()

    for p in PORTS:
        print(f'porta {p}')
        code, out = rodar_scan(p)
        if code is None:
            print(f'  erro: {out}')
            continue
        if 'denied' in out.lower():
            print('  denied, tentando chmod 777')
            os.chmod(SCAN_PATH, 0o777)
            code, out = rodar_scan(p)
        
        os.system('cd /tmp ; ./scan  -c 1000')  


 
#execute_scan()
