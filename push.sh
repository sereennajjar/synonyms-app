#!/bin/bash

read -p "Your name: " name
read -p "Your role (1=frontend, 2=backend, 3=database, 4=devops): " role
read -p "Commit message: " msg

case $role in
  1) git add templates/ ;;
  2) git add app.py requirements.txt ;;
  3) git add db/ ;;
  4) git add Dockerfile docker-compose.yml Jenkinsfile .dockerignore .gitignore push.sh ;;
  *) echo "Invalid role"; exit 1 ;;
esac

git commit -m "$name: $msg"
git push origin main