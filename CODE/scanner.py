#!/usr/bin/env python3
"""GitHub 机会扫描器 — 找出当前环境下可执行的 issue"""
import requests, json, os, sys
from datetime import datetime

def search_issues(query, per_page=10):
    url = f"https://api.github.com/search/issues?q={query}&sort=updated&per_page={per_page}"
    r = requests.get(url, timeout=15)
    if r.status_code != 200:
        return []
    return r.json().get("items", [])

def is_actionable(issue, repo_name):
    """判断这个 issue 我能不能做"""
    title = issue.get("title", "").lower()
    body = issue.get("body", "") or ""
    labels = [l["name"].lower() for l in issue.get("labels", [])]
    
    # 排除需要社交媒体/外部平台的操作
    exclude_keywords = ["video", "youtube", "tweet", "twitter", "x.com", "social", "post on"]
    for kw in exclude_keywords:
        if kw in title or kw in body.lower():
            return False, "requires_social_media"
    
    # 标记难度
    if any(l in labels for l in ["good first issue", "easy", "beginner", "documentation"]):
        difficulty = "easy"
    elif any(l in labels for l in ["help wanted", "bug"]):
        difficulty = "medium"
    else:
        difficulty = "hard"
    
    # 检查是否是文档类
    is_docs = any(kw in title for kw in ["doc", "readme", "typo", "spelling", "document"])
    
    return True, {"difficulty": difficulty, "is_docs": is_docs, "labels": labels}

def scan():
    """扫描所有可执行的 GitHub 机会"""
    results = []
    
    # 搜索 good first issue + Python
    for query in [
        "label:good-first-issue+language:python+state:open+no:assignee",
        "label:help-wanted+label:documentation+state:open",
        "label:good-first-issue+label:bug+state:open+no:assignee",
    ]:
        issues = search_issues(query, 15)
        for issue in issues:
            repo = issue["repository_url"].split("repos/")[1]
            actionable, reason = is_actionable(issue, repo)
            if actionable:
                results.append({
                    "title": issue["title"],
                    "url": issue["html_url"],
                    "repo": repo,
                    "updated": issue["updated_at"],
                    **reason
                })
    
    return results

if __name__ == "__main__":
    opportunities = scan()
    print(f"🔍 找到 {len(opportunities)} 个可执行机会:\n")
    
    by_diff = {"easy": [], "medium": [], "hard": []}
    for o in opportunities:
        by_diff[o["difficulty"]].append(o)
    
    for diff in ["easy", "medium", "hard"]:
        items = by_diff[diff][:5]
        if items:
            print(f"## {diff.upper()} ({len(items)}个)")
            for o in items:
                doc_tag = " 📄" if o["is_docs"] else ""
                print(f"  {o['title'][:70]}{doc_tag}")
                print(f"  → {o['url']}")
            print()
