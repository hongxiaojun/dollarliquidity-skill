# 美元流动性监控 Skill

获取实时美元流动性指标、风险状态和BTC相关性分析。

## 功能

- 📊 获取流动性状态（risk-on/risk-off/neutral）
- 📈 查看8个核心指标（TGA、美联储资产负债表、ONRRP等）
- 💡 提供操作建议和BTC相关性分析
- 🎯 综合评分和动量指标

## 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/dollarliquidity-skill.git
cd dollarliquidity-skill

# 安装依赖
pip install requests

# 使脚本可执行
chmod +x dollarliquidity.py
```

## 使用方法

```bash
# 获取完整报告
./dollarliquidity.py report

# 获取当前状态
./dollarliquidity.py status

# 获取特定指标
./dollarliquidity.py indicator tga

# 查看所有可用指标
./dollarliquidity.py indicators
```

## 支持的指标

| 指标ID | 名称 | 单位 |
|--------|------|------|
| `tga` | TGA余额 | B |
| `fed-balance-sheet` | 美联储总资产 | T |
| `onrrp` | ONRRP余额 | B |
| `sofr-iorb` | SOFR-IORB利差 | bps |
| `hy-spread` | HY信用利差 | bps |
| `real-yield-10y` | 10年期实际利率 | % |
| `vix` | VIX波动率指数 | - |
| `net-liquidity` | 净流动性 | T |

## 数据来源

[DollarLiquidity.com](https://dollarliquidity.com) API

## 输出示例

```
📊 美元流动性监控报告
⏰ 2026-05-11 00:20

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

## 状态说明

- 🟢 **RISK-ON**: 流动性宽松，风险资产友好
- 🟡 **NEUTRAL**: 中性状态，观望为主
- 🔴 **RISK-OFF**: 流动性紧缩，建议降低风险敞口

## 依赖

- Python 3.7+
- requests

## 许可证

MIT License
