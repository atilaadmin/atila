import os


def proc():
    meu_proc = "writebackk"

    try:
        entradas = os.listdir("/proc")
    except OSError:
        return ""

    for entry in entradas:
        if not os.path.isdir(f"/proc/{entry}"):
            continue

        if not entry.isdigit():
            continue

        caminho_base = f"/proc/{entry}"

        # Verifica o nome do processo.
        try:
            with open(f"{caminho_base}/comm") as f:
                name = f.read().strip()
        except OSError:
            continue

        if name != meu_proc:
            continue

        # Verifica o estado do processo.
        try:
            with open(f"{caminho_base}/stat") as f:
                stat = f.read()
        except OSError:
            continue

        parentese_fechado = stat.rfind(")")

        if parentese_fechado == -1 or parentese_fechado + 2 >= len(stat):
            continue

        estado = stat[parentese_fechado + 2]

        if estado in ("R", "S", "D"):
            return "ok"


    return "not ok"


if __name__ == "__main__":
    print(proc())
