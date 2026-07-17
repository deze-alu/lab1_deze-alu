#!/bin/bash

ARCHIVE_DIR="archive"
SOURCE_FILE="grades.csv"
LOG_FILE="organizer.log"

# Archive directory: create it if it does not exist
if [ ! -d "$ARCHIVE_DIR" ]; then
    mkdir "$ARCHIVE_DIR"
    echo "Created archive directory: $ARCHIVE_DIR/"
fi

# Timestamp for this run (e.g. 20251105-170000)
timestamp=$(date +%Y%m%d-%H%M%S)

if [ ! -f "$SOURCE_FILE" ]; then
    echo "Error: $SOURCE_FILE not found. Nothing to archive."
    exit 1
fi

# Rename with the timestamp and move into the archive
archived_name="grades_${timestamp}.csv"
mv "$SOURCE_FILE" "$ARCHIVE_DIR/$archived_name"

# Workspace reset: fresh empty grades.csv for the next batch
touch "$SOURCE_FILE"

# Logging the operation
echo "$timestamp | original: $SOURCE_FILE | archived: $ARCHIVE_DIR/$archived_name" >> "$LOG_FILE"

echo "Archived $SOURCE_FILE -> $ARCHIVE_DIR/$archived_name"
echo "Created a fresh empty $SOURCE_FILE"
echo "Logged the operation to $LOG_FILE"
