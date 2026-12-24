import json, urllib.request

def run(prompt):
    data=json.dumps({"model":"llama3.2","prompt":prompt,"stream":False}).encode()
    req=urllib.request.Request("http://localhost:11434/api/generate",data=data,headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=120) as r:return json.loads(r.read())["response"]
if __name__=="__main__":
    task=input("Task: ")
    print(json.dumps({"direct":run(task),"structured":run("Answer in clear numbered steps. "+task)},indent=2))