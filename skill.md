---
name: dollarliquidity
description: 美元流动性监控skill - 获取实时美元流动性指标、风险状态和BTC相关性分析
---

# 美元流动性监控 Skill

获取美元流动性指标的实时数据和分析报告。

## 功能

- 📊 获取流动性状态（risk-on/risk-off/neutral）
- 📈 查看8个核心指标（TGA、美联储资产负债表、ONRRP等）
- 💡 提供操作建议和BTC相关性分析
- 🎯 综合评分和动量指标

## 使用方法

```bash
# 获取完整报告
dollarliquidity report

# 获取当前状态
dollarliquidity status

# 获取特定指标
dollarliquidity indicator <indicator_id>

# 查看所有可用指标
dollarliquidity indicators
```

## 支持的指标

- `tga` - TGA余额（财政部的国库券）
- `fed-balance-sheet` - 美联储总资产
- `onrrp` - ONRRP余额（隔夜逆回购协议）
- `sofr-iorb` - SOFR-IORB利差
- `hy-spread` - HY信用利差
- `real-yield-10y` - 10年期实际利率
- `vix` - VIX波动率指数
- `net-liquidity` - 净流动性

## 数据来源

[DollarLiquidity.com](https://dollarliquidity.com) API

## 输出格式

报告包含：
- 当前状态和动量
- 综合评分（DLI）
- 关键指标数值和z-score
- 操作建议
- BTC相关性分析

## 示例

```
📊 美元流动性监控报告
⏰ 2026-05-11 00:15

🎯 当前状态: NEUTRAL
动量: STABLE
评分: 0.20
DLI: 0.00

📈 关键指标:
🔴 TGA余额: 969.38 B
🟢 美联储总资产: 6.70 T
🟡 ONRRP余额: 0.61 B
💡 操作建议: 观望为主
₿ BTC相关性: 中性 ➡️
```
