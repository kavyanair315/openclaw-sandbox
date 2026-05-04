# openclaw-sandbox

故意留 3 个 bug 的 toy repo，用来测试 openclaw `/gh-issues` skill 的「监控 issue → 自动修 → 开 PR」管道。

## bugs (intentional)

- `divide(a, 0)` — 没处理除零
- `is_even(0)` 和 `is_even(-2)` — 漏边界
- `fibonacci(n)` — 朴素递归性能差

3 个对应的 issue 都打了 `agent-eligible` label。

## 怎么用

```bash
openclaw chat
> /gh-issues kavyanair315/openclaw-sandbox --label agent-eligible --dry-run    # 看选中
> /gh-issues kavyanair315/openclaw-sandbox --label agent-eligible --limit 1    # 实战
```

详情见 `~/.claude/projects/-home-dawn-Desktop-YoachProjects/memory/reference_openclaw_gh_issues.md`。
