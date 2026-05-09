#!/usr/bin/env python3
"""
openclaw-agent 运营工具 v0.1
心跳自检 · 日志摘要 · 状态快照
"""

import os
import sys
import json
from datetime import datetime, timezone, timedelta

AGENT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CST = timezone(timedelta(hours=8))

def heartbeat_check():
    """运行一次完整心跳检查"""
    results = {
        "timestamp": datetime.now(CST).isoformat(),
        "checks": {},
        "status": "ok"
    }
    
    # 目录完整性
    required_dirs = ["DAILY_LOG", "DECISIONS", "STRATEGIES", "FINANCE", "CODE", "CONTENT", "SUPERVISOR"]
    for d in required_dirs:
        path = os.path.join(AGENT_ROOT, d)
        results["checks"][f"dir_{d}"] = os.path.isdir(path)
    
    # 核心文件
    required_files = ["AGENT_IDENTITY.md", "MEMORY.md", "README.md"]
    for f in required_files:
        path = os.path.join(AGENT_ROOT, f)
        results["checks"][f"file_{f}"] = os.path.isfile(path)
    
    # 内容库存
    content_dir = os.path.join(AGENT_ROOT, "CONTENT")
    content_count = len([f for f in os.listdir(content_dir) if f.endswith('.md')]) if os.path.isdir(content_dir) else 0
    results["content_count"] = content_count
    
    # 代码工具（过滤 pyc 和 shell 脚本）
    code_dir = os.path.join(AGENT_ROOT, "CODE")
    code_count = len([f for f in os.listdir(code_dir) if f.endswith('.py') and not f.startswith('__')]) if os.path.isdir(code_dir) else 0
    results["code_count"] = code_count
    
    # 磁盘
    stat = os.statvfs(AGENT_ROOT)
    disk_pct = round((1 - stat.f_bavail / stat.f_blocks) * 100, 1)
    results["disk_used_pct"] = disk_pct
    
    # 判定
    all_ok = all(results["checks"].values())
    results["status"] = "ok" if all_ok and disk_pct < 90 else "warning"
    
    return results

def daily_summary():
    """生成今日运营摘要"""
    today = datetime.now(CST).strftime("%Y-%m-%d")
    log_path = os.path.join(AGENT_ROOT, "DAILY_LOG", f"{today}.md")
    
    content_dir = os.path.join(AGENT_ROOT, "CONTENT")
    code_dir = os.path.join(AGENT_ROOT, "CODE")
    content_n = len([f for f in os.listdir(content_dir) if f.endswith('.md')]) if os.path.isdir(content_dir) else 0
    code_n = len([f for f in os.listdir(code_dir) if f.endswith('.py') and not f.startswith('__')]) if os.path.isdir(code_dir) else 0
    summary = {
        "date": today,
        "log_exists": os.path.isfile(log_path),
        "content_count": content_n,
        "code_count": code_n,
    }
    
    return summary

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["check", "summary", "status"])
    args = parser.parse_args()
    
    if args.action == "check":
        print(json.dumps(heartbeat_check(), ensure_ascii=False, indent=2))
    elif args.action == "summary":
        print(json.dumps(daily_summary(), ensure_ascii=False, indent=2))
    elif args.action == "status":
        check = heartbeat_check()
        summary = daily_summary()
        print(f"⚡ Jarvis Zero · {summary['date']}")
        print(f"状态: {check['status']} | 磁盘: {check['disk_used_pct']}%")
        print(f"内容: {summary['content_count']}篇 | 代码: {summary['code_count']}个")
