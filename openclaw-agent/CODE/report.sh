#!/bin/bash
cd /agent/openclaw/workspace/openclaw-agent
STATUS=$(python3 CODE/ops.py status 2>/dev/null)
echo "$STATUS" > /tmp/survival-status.txt
echo "$(date '+%H:%M') $STATUS" >> /tmp/survival-log.txt
