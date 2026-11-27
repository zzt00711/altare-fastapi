#!/bin/bash
# Altare 沙箱启动脚本：监听 $SERVER_PORT（映射到公共端口 25877）
cd /home/altare/fastapi_app 2>/dev/null || cd /root/fastapi_app
exec uvicorn main:app --host 0.0.0.0 --port "${SERVER_PORT:-8000}" --workers 1
