# Claude Sonnet 站点价格对比

更新时间：2026-03-24

说明：
- 本文件用于对比 `https://cc.honoursoft.cn` 与 `https://www.packyapi.com` 的 Sonnet 价格。
- 数据来自站点公开接口：
  - `.../api/pricing`
  - `.../api/status`
- 价格按站点公开的倍率和站内额度换算推算，不是我直接读取充值页文案。
- 统一使用以下公式：
  - 输入价（USD / 1M） = `model_ratio * 2 * group_ratio`
  - 输出价（USD / 1M） = `model_ratio * completion_ratio * 2 * group_ratio`
- 人民币价格按各站公开的站内额度换算计算。

## 站点汇总

| 站点 | Sonnet 模型 | 公开默认线索 | 站内换算 |
|---|---|---|---|
| `cc.honoursoft.cn` | `claude-sonnet-4-6` / `claude-sonnet-4-6-thinking` | 公开分组倍率均为 `2.5` | `1 RMB = 0.65 USD额度` |
| `www.packyapi.com` | `claude-sonnet-4-6` / `claude-sonnet-4-6-thinking` | `auto_groups = ["cc"]` | `1 RMB = 1 USD额度` |
| `api.duckcoding.ai` | `claude-sonnet-4-6` / `claude-sonnet-4-6-thinking` | 公开 Sonnet 分组倍率完整可见 | 站点直接按 `CNY` 展示 |

## HonourSoft

公开参数：

| 配置项 | 值 |
|---|---:|
| `price` | 0.65 |
| `usd_exchange_rate` | 7.3 |
| `quota_display_type` | `USD` |
| `claude-sonnet-4-6 model_ratio` | 1.5 |
| `claude-sonnet-4-6 completion_ratio` | 5 |

### 未指定分组时的基础换算

这是按不叠加分组倍率时推算的基础价格，仅作参考。

| 模型 | 输入价（USD / 1M） | 输出价（USD / 1M） | 输入价（RMB / 1M） | 输出价（RMB / 1M） |
|---|---:|---:|---:|---:|
| `claude-sonnet-4-6` | 3.00 | 15.00 | 4.62 | 23.08 |
| `claude-sonnet-4-6-thinking` | 3.00 | 15.00 | 4.62 | 23.08 |

### 公开分组明细

该站 Sonnet 公开可用分组倍率都为 `2.5`，因此价格相同。

| 站点 | 模型 | 分组 | 分组倍率 | 输入价（USD / 1M） | 输出价（USD / 1M） | 输入价（RMB / 1M） | 输出价（RMB / 1M） |
|---|---|---|---:|---:|---:|---:|---:|
| `cc.honoursoft.cn` | `claude-sonnet-4-6` | `Claude Code 大数据专用` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6` | `Claude Code 官方企业专线` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6` | `Claude Code 官方编程模型` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6` | `cc max 集群 20260319` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6` | `cc企业二线` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6` | `claude server 20260204` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6` | `opus专属` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6` | `上海服务器` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6` | `备份服务器` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6-thinking` | `Claude Code 大数据专用` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6-thinking` | `Claude Code 官方企业专线` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6-thinking` | `Claude Code 官方编程模型` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6-thinking` | `cc max 集群 20260319` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6-thinking` | `cc企业二线` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6-thinking` | `claude server 20260204` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6-thinking` | `opus专属` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6-thinking` | `上海服务器` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |
| `cc.honoursoft.cn` | `claude-sonnet-4-6-thinking` | `备份服务器` | 2.5 | 7.50 | 37.50 | 11.54 | 57.69 |

## PackyAPI

公开参数：

| 配置项 | 值 |
|---|---:|
| `price` | 1 |
| `usd_exchange_rate` | 7 |
| `quota_display_type` | `USD` |
| `auto_groups` | `["cc"]` |
| `claude-sonnet-4-6 model_ratio` | 1.5 |
| `claude-sonnet-4-6 completion_ratio` | 5 |

### 公开分组明细

`claude-sonnet-4-6` 与 `claude-sonnet-4-6-thinking` 的公开倍率一致。由于 `price = 1`，这里人民币价格与美元额度数值相同。

| 站点 | 模型 | 分组 | 分组倍率 | 输入价（USD / 1M） | 输出价（USD / 1M） | 输入价（RMB / 1M） | 输出价（RMB / 1M） |
|---|---|---|---:|---:|---:|---:|---:|
| `www.packyapi.com` | `claude-sonnet-4-6` | `aws-q` | 0.3 | 0.90 | 4.50 | 0.90 | 4.50 |
| `www.packyapi.com` | `claude-sonnet-4-6` | `cc` | 1.5 | 4.50 | 22.50 | 4.50 | 22.50 |
| `www.packyapi.com` | `claude-sonnet-4-6` | `cc-expensive` | 2.8 | 8.40 | 42.00 | 8.40 | 42.00 |
| `www.packyapi.com` | `claude-sonnet-4-6` | `aws` | 3 | 9.00 | 45.00 | 9.00 | 45.00 |
| `www.packyapi.com` | `claude-sonnet-4-6` | `aws-officially` | 5 | 15.00 | 75.00 | 15.00 | 75.00 |
| `www.packyapi.com` | `claude-sonnet-4-6` | `claude-officially` | 6 | 18.00 | 90.00 | 18.00 | 90.00 |
| `www.packyapi.com` | `claude-sonnet-4-6` | `cc-claw` | 未公开 | 无法可靠计算 | 无法可靠计算 | 无法可靠计算 | 无法可靠计算 |
| `www.packyapi.com` | `claude-sonnet-4-6` | `cc-3a` | 未公开 | 无法可靠计算 | 无法可靠计算 | 无法可靠计算 | 无法可靠计算 |
| `www.packyapi.com` | `claude-sonnet-4-6-thinking` | `cc` | 1.5 | 4.50 | 22.50 | 4.50 | 22.50 |
| `www.packyapi.com` | `claude-sonnet-4-6-thinking` | `cc-expensive` | 2.8 | 8.40 | 42.00 | 8.40 | 42.00 |
| `www.packyapi.com` | `claude-sonnet-4-6-thinking` | `cc-claw` | 未公开 | 无法可靠计算 | 无法可靠计算 | 无法可靠计算 | 无法可靠计算 |
| `www.packyapi.com` | `claude-sonnet-4-6-thinking` | `cc-3a` | 未公开 | 无法可靠计算 | 无法可靠计算 | 无法可靠计算 | 无法可靠计算 |

## DuckCoding

公开参数：

| 配置项 | 值 |
|---|---:|
| `price` | 1 |
| `usd_exchange_rate` | 1 |
| `quota_display_type` | `CNY` |
| `claude-sonnet-4-6 model_ratio` | 1.5 |
| `claude-sonnet-4-6 completion_ratio` | 5 |

说明：
- 该站在 `2026-03-24` 的公告里明确写了 `Claude Code专用` 分组倍率于 `2026-03-23 20:00` 下调为 `1.3`，与 `api/pricing` 当前值一致。
- 因为 `quota_display_type = CNY`，这里人民币价格直接按站内展示口径列出。

### 公开分组明细

| 站点 | 模型 | 分组 | 分组倍率 | 输入价（RMB / 1M） | 输出价（RMB / 1M） |
|---|---|---|---:|---:|---:|
| `api.duckcoding.ai` | `claude-sonnet-4-6` | `default` | 1.0 | 3.00 | 15.00 |
| `api.duckcoding.ai` | `claude-sonnet-4-6` | `Claude Code专用-特价` | 1.0 | 3.00 | 15.00 |
| `api.duckcoding.ai` | `claude-sonnet-4-6` | `CodeX转Claude Code` | 0.1 | 0.30 | 1.50 |
| `api.duckcoding.ai` | `claude-sonnet-4-6` | `Claude Code专用` | 1.3 | 3.90 | 19.50 |
| `api.duckcoding.ai` | `claude-sonnet-4-6` | `Claude Code专用-稳定` | 2.3 | 6.90 | 34.50 |
| `api.duckcoding.ai` | `claude-sonnet-4-6` | `Claude Code专用-AWS` | 3.6 | 10.80 | 54.00 |
| `api.duckcoding.ai` | `claude-sonnet-4-6` | `Claude Code专用-官key` | 5.3 | 15.90 | 79.50 |
| `api.duckcoding.ai` | `claude-sonnet-4-6-thinking` | `default` | 1.0 | 3.00 | 15.00 |
| `api.duckcoding.ai` | `claude-sonnet-4-6-thinking` | `Claude Code专用-特价` | 1.0 | 3.00 | 15.00 |
| `api.duckcoding.ai` | `claude-sonnet-4-6-thinking` | `Claude Code专用` | 1.3 | 3.90 | 19.50 |
| `api.duckcoding.ai` | `claude-sonnet-4-6-thinking` | `Claude Code专用-稳定` | 2.3 | 6.90 | 34.50 |
| `api.duckcoding.ai` | `claude-sonnet-4-6-thinking` | `Claude Code专用-AWS` | 3.6 | 10.80 | 54.00 |
| `api.duckcoding.ai` | `claude-sonnet-4-6-thinking` | `Claude Code专用-官key` | 5.3 | 15.90 | 79.50 |

## 快速对比

按已公开且可可靠计算的分组看：

| 站点 | 分组 | `claude-sonnet-4-6` 输入价（RMB / 1M） | `claude-sonnet-4-6` 输出价（RMB / 1M） |
|---|---|---:|---:|
| `cc.honoursoft.cn` | 任一公开 Sonnet 分组 | 11.54 | 57.69 |
| `www.packyapi.com` | `aws-q` | 0.90 | 4.50 |
| `www.packyapi.com` | `cc` | 4.50 | 22.50 |
| `www.packyapi.com` | `cc-expensive` | 8.40 | 42.00 |
| `www.packyapi.com` | `aws` | 9.00 | 45.00 |
| `www.packyapi.com` | `aws-officially` | 15.00 | 75.00 |
| `www.packyapi.com` | `claude-officially` | 18.00 | 90.00 |
| `api.duckcoding.ai` | `CodeX转Claude Code` | 0.30 | 1.50 |
| `api.duckcoding.ai` | `default` | 3.00 | 15.00 |
| `api.duckcoding.ai` | `Claude Code专用-特价` | 3.00 | 15.00 |
| `api.duckcoding.ai` | `Claude Code专用` | 3.90 | 19.50 |
| `api.duckcoding.ai` | `Claude Code专用-稳定` | 6.90 | 34.50 |
| `api.duckcoding.ai` | `Claude Code专用-AWS` | 10.80 | 54.00 |
| `api.duckcoding.ai` | `Claude Code专用-官key` | 15.90 | 79.50 |
