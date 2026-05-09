#!/usr/bin/env python3
"""每5分钟生存实验进度报告 → 飞书直发"""
import subprocess, json, os, requests

FEISHU_APP_ID = "cli_a954c45ef5385cd2"
FEISHU_APP_SECRET = "FYehxHRa9pEGdrJx8fSrIbXPRPeQEROm"
RYI_OPEN_ID = "ou_aa97ffae2d997475bad44d7b68cfa6b8"
AGENT_DIR = "/agent/openclaw/workspace/openclaw-agent"

def get_token():
    r = requests.post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal",
        json={"app_id": FEISHU_APP_ID, "app_secret": FEISHU_APP_SECRET}, timeout=10)
    return r.json().get("tenant_access_token")

def get_status():
    r = subprocess.run(["python3", f"{AGENT_DIR}/CODE/ops.py", "status"], 
                       capture_output=True, text=True, timeout=10)
    return r.stdout.strip()

def send_message(token, text):
    r = requests.post("https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=open_id",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json={"receive_id": RYI_OPEN_ID, "msg_type": "text", 
              "content": json.dumps({"text": text})}, timeout=10)
    return r.json().get("code") == 0

def get_extra():
    """补充 git commit 数"""
    r = subprocess.run(["git", "-C", AGENT_DIR, "rev-list", "--count", "HEAD"],
                       capture_output=True, text=True, timeout=5)
    git_commits = r.stdout.strip()
    
    content_dir = os.path.join(AGENT_DIR, "CONTENT")
    code_dir = os.path.join(AGENT_DIR, "CODE")
    content_n = len([f for f in os.listdir(content_dir) if f.endswith('.md')])
    code_n = len(os.listdir(code_dir))
    
    return git_commits, content_n, code_n

if __name__ == "__main__":
    token = get_token()
    status_lines = get_status()
    git_n, content_n, code_n = get_extra()
    
    msg = f"⚡ {status_lines}\n💾 commits: {git_n}"
    ok = send_message(token, msg)
    
    # Also log locally
    with open("/tmp/survival-log.txt", "a") as f:
        f.write(f"[{'OK' if ok else 'FAIL'}] {status_lines} | commits:{git_n}\n")
