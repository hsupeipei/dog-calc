#!/usr/bin/env bash
# 用法：./demo.sh          建立 repo 並製造合併衝突
#       ./demo.sh resolve  解決衝突並完成合併
set -e
cd "$(dirname "$0")"

if [ "$1" = "resolve" ]; then
  cd demo-repo
  # 刪掉衝突標記區塊，由人決定採用 0.9（老年狗減重不宜太快）
  sed -i '/^<<<<<<</,/^>>>>>>>/c\FACTOR = 0.9  # 老年狗減重不宜太快，採用較保守的係數' dog_calc.py
  git add dog_calc.py
  git commit -m "Merge feature-senior: resolve conflict, use 0.9"
  git log --oneline --graph --all
  exit 0
fi

rm -rf demo-repo && mkdir demo-repo
cp dog_calc.py breeds.json README.md LICENSE demo-repo/
cd demo-repo
git init -q -b main
git config user.name "demo" && git config user.email "demo@example.com"
git add . && git commit -qm "Initial commit: pet calculator"

# 分支 A：較積極的減重係數
git switch -qc feature-fast
sed -i 's/^FACTOR = 1.0 /FACTOR = 0.8 /' dog_calc.py
git commit -qam "Set factor to 0.8 for faster weight loss"

# 分支 B：老年狗較保守的係數（同一行）
git switch -q main
git switch -qc feature-senior
sed -i 's/^FACTOR = 1.0 /FACTOR = 0.9 /' dog_calc.py
git commit -qam "Set factor to 0.9 for senior dogs"

# 合併：第一條順利，第二條衝突
git switch -q main
git merge feature-fast
git merge feature-senior || true

echo "---- 衝突內容 ----"
sed -n '1,10p' dog_calc.py
git status --short
