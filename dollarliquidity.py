#!/usr/bin/env python3
"""
美元流动性监控Skill
获取实时美元流动性指标、风险状态和BTC相关性分析

数据来源: DollarLiquidity.com API
"""

import sys
import json
import requests
from datetime import datetime
from typing import Dict, List, Optional

class DollarLiquidityMonitor:
    """美元流动性监控器"""

    def __init__(self):
        self.api_base = "https://dollarliquidity.com/api"
        self.indicators = {
            "tga": {"name": "TGA余额", "unit": "B"},
            "fed-balance-sheet": {"name": "美联储总资产", "unit": "T"},
            "onrrp": {"name": "ONRRP余额", "unit": "B"},
            "sofr-iorb": {"name": "SOFR-IORB利差", "unit": "bps"},
            "hy-spread": {"name": "HY信用利差", "unit": "bps"},
            "real-yield-10y": {"name": "10Y实际利率", "unit": "%"},
            "vix": {"name": "VIX波动率", "unit": ""},
            "net-liquidity": {"name": "净流动性", "unit": "T"},
        }

    def get_regime(self) -> dict:
        """获取流动性评分"""
        try:
            r = requests.get(f"{self.api_base}/regime", timeout=10)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            print(f"❌ 获取regime失败: {e}")
            return {}

    def get_indicator(self, indicator_id: str, days: int = 7) -> dict:
        """获取指标数据"""
        try:
            url = f"{self.api_base}/series/{indicator_id}?days={days}"
            r = requests.get(url, timeout=10)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            print(f"❌ 获取{indicator_id}失败: {e}")
            return {}

    def format_status(self, regime: dict) -> str:
        """格式化状态信息"""
        if not regime:
            return "❌ 无法获取数据"

        status = regime.get('status', 'unknown').upper()
        momentum = regime.get('momentum', 'unknown').upper()
        score = regime.get('compositeScore', 0)
        dli = regime.get('dliTight', 0)

        emoji = "🟢" if status == "RISK-ON" else "🔴" if status == "RISK-OFF" else "🟡"

        return f"""{emoji} 当前状态: {status}
动量: {momentum}
评分: {score:.2f}
DLI: {dli:.2f}"""

    def format_indicator(self, indicator_id: str, data: dict) -> str:
        """格式化指标信息"""
        if not data or "data" not in data or not data["data"]:
            return f"❌ 无法获取 {indicator_id} 数据"

        info = self.indicators.get(indicator_id, {"name": indicator_id, "unit": ""})
        latest = data["data"][0]
        value = latest.get("value", 0)
        zscore = latest.get("zScore", 0)

        emoji = "🟢" if -0.5 <= zscore <= 0.5 else "🟡" if -1 <= zscore <= 1 else "🔴"

        return f"""{emoji} {info['name']}: {value:.2f} {info['unit']}
Z-Score: {zscore:.2f}"""

    def generate_report(self) -> str:
        """生成完整报告"""
        regime = self.get_regime()
        if not regime:
            return "❌ 无法获取数据"

        # 获取指标数据
        indicators_data = {}
        for ind_id in list(self.indicators.keys())[:6]:
            data = self.get_indicator(ind_id, days=7)
            if data and "data" in data and data["data"]:
                latest = data["data"][0]
                indicators_data[ind_id] = {
                    "name": self.indicators[ind_id]["name"],
                    "value": latest.get("value"),
                    "zscore": latest.get("zScore", 0),
                    "unit": self.indicators[ind_id]["unit"]
                }

        # 生成报告
        return self._format_report(regime, indicators_data)

    def _format_report(self, regime: dict, indicators: dict) -> str:
        """格式化完整报告"""
        report = f"""📊 美元流动性监控报告
{'='*40}

⏰ {datetime.now().strftime('%Y-%m-%d %H:%M')}

🎯 当前状态
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
状态: {regime.get('status', 'unknown').upper()}
动量: {regime.get('momentum', 'unknown').upper()}
评分: {regime.get('compositeScore', 0):.2f}
DLI: {regime.get('dliTight', 0):.2f}

📈 关键指标
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

        # 显示前6个指标
        count = 0
        for ind_id, info in self.indicators.items():
            if ind_id in indicators:
                data = indicators[ind_id]
                name = data["name"]
                value = data["value"]
                unit = data["unit"]
                zscore = data["zscore"]

                emoji = "🟢" if -0.5 <= zscore <= 0.5 else "🟡" if -1 <= zscore <= 1 else "🔴"
                report += f"{emoji} {name}: {value:.2f} {unit}\n"
                count += 1
                if count >= 6:
                    break

        # 添加建议
        status = regime.get('status', 'unknown')
        momentum = regime.get('momentum', 'unknown')

        report += "\n💡 操作建议\n"
        report += "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"

        if status == "risk-on" and momentum == "improving":
            suggestion = "流动性宽松且改善 → 风险资产友好"
        elif status == "risk-on" and momentum == "stable":
            suggestion = "流动性宽松但稳定 → 维持仓位"
        elif status == "risk-off" and momentum == "deteriorating":
            suggestion = "流动性紧缩且恶化 → 建议降低风险敞口"
        elif status == "neutral" and momentum == "improving":
            suggestion = "中性但改善 → 可逐步增加敞口"
        elif status == "neutral" and momentum == "deteriorating":
            suggestion = "中性但恶化 → 谨慎，适当降低敞口"
        else:
            suggestion = "中性状态 → 观望为主"

        report += f"  {suggestion}\n"

        # BTC相关性
        score = regime.get('compositeScore', 0)
        report += "\n₿ BTC相关性\n"
        report += "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"

        if score > 0.5:
            btc_hint = "流动性环境对BTC有利 📈"
        elif score < -0.5:
            btc_hint = "流动性环境对BTC不利 📉"
        else:
            btc_hint = "流动性环境对BTC影响中性 ➡️"

        report += f"  {btc_hint}\n"
        report += f"\n{'='*40}\n"

        return report

def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("用法: dollarliquidity <command> [args]")
        print("")
        print("命令:")
        print("  report              获取完整报告")
        print("  status              获取当前状态")
        print("  indicator <id>     获取特定指标")
        print("  indicators          列出所有可用指标")
        print("")
        print("示例:")
        print("  dollarliquidity report")
        print("  dollarliquidity indicator tga")
        sys.exit(1)

    command = sys.argv[1]
    monitor = DollarLiquidityMonitor()

    if command == "report":
        print(monitor.generate_report())

    elif command == "status":
        regime = monitor.get_regime()
        print(monitor.format_status(regime))

    elif command == "indicator":
        if len(sys.argv) < 3:
            print("❌ 请指定指标ID")
            print("示例: dollarliquidity indicator tga")
            sys.exit(1)

        indicator_id = sys.argv[2]
        if indicator_id not in monitor.indicators:
            print(f"❌ 未知指标: {indicator_id}")
            print("使用 'dollarliquidity indicators' 查看所有可用指标")
            sys.exit(1)

        data = monitor.get_indicator(indicator_id)
        print(monitor.format_indicator(indicator_id, data))

    elif command == "indicators":
        print("📋 可用指标:")
        print("="*40)
        for ind_id, info in monitor.indicators.items():
            print(f"  {ind_id:20s} - {info['name']}")

    else:
        print(f"❌ 未知命令: {command}")
        sys.exit(1)

if __name__ == "__main__":
    main()
