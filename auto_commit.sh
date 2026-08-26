#!/bin/bash

cd /home/it26120140/git-cron-project || exit 1

./job.sh

git add job.log

if git diff --cached --quiet
then
    echo "No changes to commit"
else
    git commit -m "Automated job log update"
fi

