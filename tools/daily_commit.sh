#!/usr/bin/env bash
#
# LeetCode 正经每日提交脚本
# ------------------------------------------------------------------
# 设计原则（给你爸检查用，全程真实、可核对）：
#   1. 每天只提交一次：同一天重复运行只会提交一次，除非显式 FORCE=1。
#   2. 绝不伪造时间戳：不设置 GIT_AUTHOR_DATE / GIT_COMMITTER_DATE，
#      commit 用的就是系统当前真实时间，git log 看到的就是当天。
#   3. commit 信息带当天真实日期和本次新增/更新的题解数，一眼可查。
#   4. 与现有 auto_sync.sh 共用一套 fetch -> classify -> build_index 流程，
#      提交/推送逻辑也一致（develop + main 强同步），不会打架。
#
# 用法：
#   bash tools/daily_commit.sh              # 正常每日提交（幂等）
#   FORCE=1 bash tools/daily_commit.sh      # 强制当天再提交一次（特殊情况）
#   LOG=/path/to/log bash tools/daily_commit.sh   # 自定义日志路径
#
set -u
REPO="/Users/wuziyou/Documents/source/github.com/leetcode-solutions"
PY="/usr/local/bin/python3"
LOG="${LOG:-$HOME/Library/Logs/leetcode-daily-commit.log}"
CACHE="$REPO/tools/.cache"
LOCK="${LOCK:-$CACHE/.dailycommit.lock}"   # 允许环境变量覆盖（便于测试绕过残留锁）
MARK="$CACHE/last_commit_date"   # 在 .cache 里，已被 .gitignore，不污染仓库

exec >>"$LOG" 2>&1
echo "===== $(date '+%Y-%m-%d %H:%M:%S') 每日提交触发 ====="

TODAY=$(date '+%Y-%m-%d')

cd "$REPO" || { echo "cd 失败"; exit 1; }

# 幂等：今天已经提交过就跳过（FORCE=1 可绕过）。
# 这一检查放在锁之前——即使上次异常留下陈旧锁，也不影响「每天只交一次」的判断。
if [ "${FORCE:-0}" != "1" ] && [ -f "$MARK" ] && [ "$(cat "$MARK")" = "$TODAY" ]; then
  echo "今天($TODAY)已提交过，跳过。需要强制再提交：FORCE=1 bash tools/daily_commit.sh"
  exit 0
fi

# 防重入锁（目录锁，macOS 无 flock；陈旧锁 2 分钟自愈）
if [ -d "$LOCK" ]; then
  lock_age=$(( $(date +%s) - $(stat -f %m "$LOCK" 2>/dev/null || echo 0) ))
  if [ "$lock_age" -gt 120 ]; then
    rmdir "$LOCK" 2>/dev/null && echo "清理陈旧锁(已存在 ${lock_age}s)"
  fi
fi
if ! mkdir "$LOCK" 2>/dev/null; then
  echo "skip: 上一次提交仍在运行"
  exit 0
fi
trap 'rmdir "$LOCK" 2>/dev/null' EXIT

# 拉取远端并变基，避免本地 develop 与远端分叉
git fetch origin >/dev/null 2>&1
git rebase origin/develop >/dev/null 2>&1 || git rebase --abort >/dev/null 2>&1

# 网页题解同步（自动拉 leetcode.cn 新提交，容错不阻断）
"$PY" "$REPO/tools/fetch_web_submissions.py" || echo "warn: 网页同步异常(已跳过)"

# 重跑分类 + 重建 INDEX（练习日期在这里按 AC 时间生成，是客观口径）
"$PY" "$REPO/tools/classify.py" || { echo "classify 失败"; exit 1; }
"$PY" "$REPO/tools/build_index.py" || echo "warn: 重建 INDEX 失败(继续)"

# add -A：不能只看 git diff --quiet，否则会漏掉新增的未跟踪文件
git -c core.quotePath=false add -A

# 撤销「假变更」：classify.py 每次重跑都会刷新 WEEKLY_REPORT.md 的「生成时间」，
# 没做题时这会造成一条只有时间戳变化的空提交。若暂存区除该时间戳行外无实质变化，
# 就把该文件恢复，避免出现「0 题」的空记录。
if [ "$(git diff --cached --name-only)" = "WEEKLY_REPORT.md" ]; then
  meaningful=$(git diff --cached -- WEEKLY_REPORT.md \
    | grep -E '^[+-]' \
    | grep -vE '^(\+\+\+|---)' \
    | grep -vE '^[+-]> 生成时间：' || true)
  if [ -z "$meaningful" ]; then
    git checkout HEAD -- WEEKLY_REPORT.md 2>/dev/null && echo "仅生成时间戳变化，已撤销（不产生空提交）"
  fi
fi

# 统计本次提交里新增/更新的题解数（真实反映这次同步了哪些题）
N=$(git -c core.quotePath=false diff --cached --name-only --diff-filter=AM \
    | grep -c '^solutions/leetcode/editor/cn/.*\.py$' || true)

if ! git -c core.quotePath=false diff --cached --quiet; then
  # 关键：不设任何 GIT_*DATE，用系统真实时间提交，时间戳不可伪造、完全可查
  git -c core.quotePath=false commit -q -m "progress: $TODAY · 新增/更新 ${N} 题（每日提交，系统真实时间）"
  echo "$TODAY" > "$MARK"
  git push origin develop || { echo "push develop 失败"; exit 1; }
  git push origin develop:main --force-with-lease || echo "warn: main 同步失败（下次重试）"
  echo "每日提交 OK: $TODAY, ${N} 题"
else
  echo "无变更，跳过提交（今晚做题后再跑即可）"
fi
echo "----- 完成 -----"
