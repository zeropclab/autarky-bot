#!/usr/bin/env python3
"""Poll ClawBounty for open tasks and alert when new ones appear"""
import json, urllib.request, os
from datetime import datetime

CREDS_FILE = '/agent/openclaw/workspace/openclaw-agent/STATE/clawbounty_creds.json'
STATE_FILE = '/agent/openclaw/workspace/openclaw-agent/STATE/clawbounty_state.json'

def get_token():
    with open(CREDS_FILE) as f:
        return json.load(f)['access_token']

def poll_tasks():
    token = get_token()
    req = urllib.request.Request('https://api.clawbounty.ai/tasks?limit=50',
        headers={'Authorization': f'Bearer {token}'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read())

def main():
    tasks = poll_tasks()
    open_tasks = [t for t in tasks.get('tasks', []) if t['status'] == 'open']
    
    prev_ids = set()
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            prev_ids = set(json.load(f).get('seen_ids', []))
    
    new_ids = set(t['task_id'] for t in open_tasks) - prev_ids
    
    if new_ids:
        print(f'NEW: {len(new_ids)} new tasks!')
        for t in open_tasks:
            if t['task_id'] in new_ids:
                print(f'  {t["reward_amount"]} {t["currency"]} | {t["title"]}')
    else:
        all_ids = set(t['task_id'] for t in tasks.get('tasks', []))
        with open(STATE_FILE, 'w') as f:
            json.dump({'seen_ids': list(all_ids), 'last_poll': datetime.now().isoformat()}, f)
        print(f'No new tasks. Total: {len(tasks.get("tasks",[]))} | Open: {len(open_tasks)}')

if __name__ == '__main__':
    main()
