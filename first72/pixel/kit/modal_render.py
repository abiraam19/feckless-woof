"""Draws an episode on up to 100 Modal machines at once. Started by .github/workflows/modal.yml (change first72/pixel/MODAL.json and push).
MODAL.json: {"ep":"ep3","from":0,"to":2330,"run":1}   by hand: modal run kit/modal_render.py --ep ep3 --a 0 --z 2330"""
import os, subprocess, time, modal
PX = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
W, RUN = 4, 6      # browsers per machine, frames in a row per browser
image = (modal.Image.debian_slim(python_version="3.12").apt_install("curl", "ca-certificates")
    .run_commands("curl -fsSL https://nodejs.org/dist/v22.12.0/node-v22.12.0-linux-x64.tar.gz | tar xz -C /usr/local --strip-components=1",
                  "mkdir -p /t && cd /t && npm init -y >/dev/null && npm i --no-audit --no-fund three@0.170.0 playwright@1.63.0 && npx playwright install --with-deps chromium")
    .env({"NODE_PATH": "/t/node_modules", "THREE_DIR": "/t/node_modules/three"})
    .add_local_dir(PX, "/w/pixel", ignore=["**/out/**", "**/dub/**", "**/dub2/**", "sfx/**"]))
app = modal.App("first72-render", image=image)

@app.function(cpu=2.0, memory=6144, timeout=900, max_containers=100, retries=1)      # cpu 2 = 2 real cores = 4 threads
def draw(ep, runs, root="/w/pixel"):
    """runs: one list of (from, to) per browser. Gives back [(frame, jpg)] and the seconds used."""
    t = time.time(); d = f"{root}/{ep}"; os.makedirs(d + "/out", exist_ok=True); o = f"/tmp/f{runs[0][0][0]}"
    ps = [subprocess.Popen(["node", "../kit/render.cjs", ".", o, *[f"{a}-{z}" for a, z in r]], cwd=d, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for r in runs if r]
    log = "\n".join(p.communicate()[0] for p in ps)
    if any(p.returncode for p in ps) or "ERR" in log or "404" in log: raise RuntimeError(log[-1500:])
    return [(n, open(f"{o}/{n}", "rb").read()) for n in sorted(os.listdir(o))], time.time() - t, log

def deal(a, z, machines=100):      # frames dealt out like cards, so that slow shots are shared
    runs = [(i, min(i + RUN, z)) for i in range(a, z, RUN)]; m = min(machines, -(-len(runs) // W))
    return [q for q in ([runs[k + j * m::m * W] for j in range(W)] for k in range(m)) if any(q)]

@app.local_entrypoint()
def main(ep: str, a: int, z: int, out: str = "modal-frames"):
    os.makedirs(out, exist_ok=True); jobs = deal(a, z); t = time.time(); n = 0; used = []; first = None
    for frames, s, log in draw.starmap([(ep, j) for j in jobs], order_outputs=False):
        first = first or time.time() - t; used.append(s); n += len(frames)
        for name, b in frames: open(f"{out}/{name}", "wb").write(b)
        if len(used) == 1: print(log)
    el = time.time() - t; core = sum(used) * 2
    print(f"RESULT {n} of {z - a} frames, {len(jobs)} machines, {el:.0f} s in all, first machine back after {first:.0f} s, a machine worked {min(used):.0f}-{max(used):.0f} s, about ${core * 3.942e-5 + sum(used) * 6 * 6.67e-6:.2f} of compute")
    assert n == z - a
