#!/usr/bin/env python3
"""generate_seedance.py - run a start frame + motion prompt through Seedance (ModelArk).
Usage: python3 scripts/generate_seedance.py <image.png> "<prompt>" <out.mp4> [--dur 5]
Reads ARK_API_KEY / ARK_BASE / ARK_MODEL from a local .env (copy .env.example first).
Bring your own keys - see 00-SETUP-KEYS.md. Activate the model in the Ark Console
first (ModelNotOpen = not activated).
"""
import sys, os, json, time, base64, pathlib, subprocess, urllib.request
ROOT=pathlib.Path(__file__).resolve().parents[1]
cfg=dict(os.environ)
envf=ROOT/".env"
if envf.exists():
    for line in envf.read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k,v=line.split("=",1); cfg.setdefault(k.strip(), v.strip())
missing=[k for k in ("ARK_API_KEY","ARK_BASE","ARK_MODEL") if not cfg.get(k) or cfg[k].startswith("your-")]
if missing:
    raise SystemExit(
        "Missing keys: "+", ".join(missing)+
        ".\nThis package ships with no keys. Copy .env.example to .env and add your own,"
        " or set them as environment variables. See 00-SETUP-KEYS.md.")
KEY=cfg["ARK_API_KEY"]; BASE=cfg["ARK_BASE"]; MODEL=cfg.get("ARK_MODEL")
H={"Authorization":f"Bearer {KEY}","Content-Type":"application/json"}
def api(method,path,body=None):
    data=json.dumps(body).encode() if body else None
    r=urllib.request.Request(BASE+path,data=data,headers=H,method=method)
    try:
        resp=urllib.request.urlopen(r,timeout=120)
        return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8","replace")

def main():
    img_path, prompt, out = sys.argv[1], sys.argv[2], sys.argv[3]
    dur = sys.argv[sys.argv.index("--dur")+1] if "--dur" in sys.argv else "5"
    jpg="/tmp/_seed_in.jpg"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",img_path,"-vf","scale=720:1280","-q:v","4",jpg],check=True)
    b64=base64.b64encode(pathlib.Path(jpg).read_bytes()).decode()
    body={"model":MODEL,"content":[
        {"type":"text","text":prompt+f" --ratio 9:16 --duration {dur}"},
        {"type":"image_url","image_url":{"url":f"data:image/jpeg;base64,{b64}"}}]}
    code,resp=api("POST","/contents/generations/tasks",body)
    if not (isinstance(resp,dict) and resp.get("id")):
        print("create failed:",code,resp); return
    tid=resp["id"]; print("task:",tid,"polling...")
    for _ in range(120):
        time.sleep(5)
        _,t=api("GET",f"/contents/generations/tasks/{tid}")
        st=t.get("status")
        print("  ",st)
        if st=="succeeded":
            url=t.get("content",{}).get("video_url")
            tmp=out+".raw.mp4"; urllib.request.urlretrieve(url,tmp)
            # strip native audio (voice-to-voice SOP: no SFX) -> silent clip
            subprocess.run(["ffmpeg","-y","-loglevel","error","-i",tmp,"-an","-c:v","copy",out],check=True)
            os.remove(tmp); print("DONE ->",out,"(audio stripped)"); return
        if st in ("failed","canceled"):
            print("task",st,t); return
    print("timed out")
if __name__=="__main__": main()
