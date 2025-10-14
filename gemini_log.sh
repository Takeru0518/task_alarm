#!/bin/bash
LOG_MESSAGE="$LOG_MESSAGE"
LOG_FILE="C:/dev3/タスクアラーム(自分用)/gemini_log.txt"
TIMESTAMP=$(date +"%Y-%m-%d %H:%M:%S")
echo "[$TIMESTAMP] $LOG_MESSAGE" >> "$LOG_FILE"