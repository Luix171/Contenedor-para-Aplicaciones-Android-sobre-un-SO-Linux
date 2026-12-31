#!/usr/bin/env python3
import csv, os, subprocess, sys, time
from pathlib import Path

CG = Path("/sys/fs/cgroup/lxc.payload.waydroid")
CSV_PATH = Path(__file__).resolve().parent / "estres_memoria.csv"
STEP_MIB = 128
MAX_STEPS = 12

def read_kv(path):
    out = {}
    for line in path.read_text().splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[1].isdigit():
            out[parts[0]] = int(parts[1])
    return out

def read_mem_avail_mib():
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) / 1024.0
    return 0.0

def read_zram_mib():
    parts = Path("/sys/block/zram0/mm_stat").read_text().split()
    orig = int(parts[0]) / (1024 * 1024)
    comp = int(parts[1]) / (1024 * 1024)
    ratio = (orig / comp) if comp > 0 else 0.0
    return orig, comp, ratio

def read_psi():
    some10 = full10 = 0.0
    for line in (CG / "memory.pressure").read_text().splitlines():
        for tok in line.split():
            if tok.startswith("avg10="):
                val = float(tok.split("=")[1])
                if line.startswith("some "):
                    some10 = val
                elif line.startswith("full "):
                    full10 = val
    return some10, full10

def snapshot(label, alloc_mib):
    cur = int((CG / "memory.current").read_text().strip()) / (1024 * 1024)
    st = read_kv(CG / "memory.stat")
    ev = read_kv(CG / "memory.events")
    zorig, zcomp, zratio = read_zram_mib()
    s10, f10 = read_psi()
    return {
        "paso": label,
        "alloc_mib": alloc_mib,
        "host_avail_mib": round(read_mem_avail_mib(), 1),
        "cgroup_cur_mib": round(cur, 1),
        "anon_mib": round(st.get("anon", 0) / (1024 * 1024), 1),
        "file_mib": round(st.get("file", 0) / (1024 * 1024), 1),
        "zram_orig_mib": round(zorig, 1),
        "zram_compr_mib": round(zcomp, 1),
        "zram_ratio": round(zratio, 2),
        "high": ev.get("high", 0),
        "max": ev.get("max", 0),
        "oom": ev.get("oom", 0),
        "oom_kill": ev.get("oom_kill", 0),
        "psi_some10": s10,
        "psi_full10": f10,
    }

def worker():
    (CG / "cgroup.procs").write_text(f"{os.getpid()}\n")
    sys.stdout.write("READY\n")
    sys.stdout.flush()
    chunks = []
    # Patron realista: 1 KiB aleatorio + 3 KiB repetitivo = pagina 4 KiB (~3:1 LZ4)
    pattern = os.urandom(1024) + (b"ANDROID_SO_TEST_" * 192)
    for line in sys.stdin:
        cmd = line.strip()
        if cmd == "stop":
            break
        mb = int(cmd)
        chunks.append(bytearray(pattern * (256 * mb)))
        sys.stdout.write("OK\n")
        sys.stdout.flush()

def main():
    if "--worker" in sys.argv:
        worker()
        return

    base = snapshot("base", 0)
    rows = [base]
    header = list(base.keys())
    print(f"{'paso':>8} {'alloc':>6} {'hAvail':>7} {'cgCur':>7} {'anon':>7} {'file':>7} {'zOrig':>6} {'zCmp':>6} {'ratio':>5} {'high':>5} {'max':>3} {'oom':>3} {'kill':>4} {'pSome':>5}")
    def show(r):
        print(f"{r['paso']:>8} {r['alloc_mib']:>6} {r['host_avail_mib']:>7.1f} {r['cgroup_cur_mib']:>7.1f} {r['anon_mib']:>7.1f} {r['file_mib']:>7.1f} {r['zram_orig_mib']:>6.1f} {r['zram_compr_mib']:>6.1f} {r['zram_ratio']:>5.2f} {r['high']:>5} {r['max']:>3} {r['oom']:>3} {r['oom_kill']:>4} {r['psi_some10']:>5.2f}")

    show(base)
    proc = subprocess.Popen(
        [sys.executable, __file__, "--worker"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
    )
    alloc = 0
    try:
        assert proc.stdout.readline().strip() == "READY"
        for i in range(1, MAX_STEPS + 1):
            try:
                proc.stdin.write(f"{STEP_MIB}\n")
                proc.stdin.flush()
            except BrokenPipeError:
                print("-> Proceso hijo terminado por OOM/limite (host intacto).")
                break
            resp = proc.stdout.readline().strip()
            if resp != "OK" or proc.poll() is not None:
                print(f"-> Proceso hijo detenido (rc={proc.poll()}, resp={resp!r}).")
                rows.append(snapshot(f"end_{i}", alloc))
                show(rows[-1])
                break
            alloc += STEP_MIB
            time.sleep(3)
            r = snapshot(f"step_{i}", alloc)
            rows.append(r)
            show(r)
            if r["max"] > base["max"] or r["oom"] > base["oom"] or r["oom_kill"] > base["oom_kill"]:
                print("-> PARADA SEGURA: memory.max / OOM activado dentro del contenedor.")
                break
            if r["host_avail_mib"] < 450:
                print("-> PARADA SEGURA: RAM disponible del host < 450 MiB.")
                break
    finally:
        if proc.poll() is None:
            try:
                proc.stdin.write("stop\n")
                proc.stdin.flush()
            except BrokenPipeError:
                pass
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
        time.sleep(6)
        rec = snapshot("recov", 0)
        rows.append(rec)
        show(rec)
        with CSV_PATH.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=header)
            w.writeheader()
            w.writerows(rows)
        print(f"CSV guardado en: {CSV_PATH}")

if __name__ == "__main__":
    main()
