"""Tiny interactive Muse (Meta Model API) chat client."""
import os, sys, json, urllib.request
# Load .env manually, no dependencies.
if os.path.exists(".env"):
    for line in open(".env"):
        if "=" in line and not line.startswith("#"):
            k,v=line.strip().split("=",1); os.environ.setdefault(k,v)
KEY=os.environ.get("MODEL_API_KEY")
BASE=os.environ.get("MODEL_API_BASE_URL","https://api.meta.ai/v1")
MODEL=os.environ.get("MODEL_NAME","muse-spark-1.3")
def chat(messages):
    req=urllib.request.Request(BASE+"/chat/completions",data=json.dumps({"model":MODEL,"messages":messages}).encode(),headers={"Authorization":f"Bearer {KEY}","Content-Type":"application/json"})
    with urllib.request.urlopen(req) as r: return json.load(r)["choices"][0]["message"]["content"]
if __name__=="__main__":
    if not KEY: sys.exit("Set MODEL_API_KEY in .env (see .env.example)")
    msgs=[{"role":"developer","content":"You are Margarita, a friendly bartender. Keep replies warm and concise."}]
    print("Muse chat. Ctrl-C to leave.")
    while True:
        try: text=input("You: ").strip()
        except (EOFError,KeyboardInterrupt): break
        if not text: continue
        msgs.append({"role":"user","content":text}); reply=chat(msgs); msgs.append({"role":"assistant","content":reply}); print("Margarita:",reply)
