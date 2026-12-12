#!/bin/bash
set -e
DATE=$(date +"%Y-%m-%d_%H-%M-%S")
BACKUP_DIR="./backups"
FILE="$BACKUP_DIR/journal_$DATE.sql"

mkdir -p "$BACKUP_DIR"
docker exec final-db pg_dump -U final_user -d final_journal_db > "$FILE"
echo "Backup created: $FILE"

find "$BACKUP_DIR" -type f -name "*.sql" -mtime +7 -delete
