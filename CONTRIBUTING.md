# 贡献指南

1. 编辑 [`data/slang.json`](data/slang.json)，在 `terms` 数组中添加词条：

   ```json
   {
     "term": "小刀",
     "aliases": ["可小刀", "微刀"],
     "category": "bargain",
     "meaning": "可小幅度便宜，一般是抹零或几十块。",
     "example": "诚心要可小刀。",
     "risk": "low"
   }
   ```

   | 字段 | 必填 | 说明 |
   | --- | --- | --- |
   | `term` | 是 | 黑话本体，不可重复 |
   | `aliases` | 否 | 同义/变体写法 |
   | `category` | 是 | 必须是 `categories` 中的 key |
   | `meaning` | 是 | 通俗解释 |
   | `example` | 否 | 例句 |
   | `risk` | 否 | `high` / `medium` / `low`，诈骗或易踩坑词条请标注 |

2. 运行 `python3 scripts/build.py` 重新生成 README。
3. 提交 PR。CI 会运行 `python3 scripts/build.py --check` 校验数据格式与 README 是否同步。
