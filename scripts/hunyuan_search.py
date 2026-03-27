#!/usr/bin/env python3
"""
客户分析专用 - 混元联网搜索封装

复用 weixin-search skill 的 hunyuan_search.py 核心能力，
提供客户分析场景的多维度搜索。

用法:
  python hunyuan_search.py "搜索关键词"
  python hunyuan_search.py "搜索关键词" --type article|policy|leader|account|benchmark
  python hunyuan_search.py --customer "三门县应急管理局" --industry "应急管理" --city "台州"
"""
import argparse
import json
import os
import sys

# Fix Windows GBK encoding
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

# 复用已有的混元搜索核心模块
HUNYUAN_SCRIPT_DIR = r"C:\Users\Administrator\.openclaw\skills\weixin-search\scripts"
sys.path.insert(0, HUNYUAN_SCRIPT_DIR)
from hunyuan_search import search_weixin


# 搜索关键词增强模板（保持简短以触发联网搜索）
QUERY_TEMPLATES = {
    "article": "{query} 微信公众号 最新文章",
    "policy": "{query} 最新政策 工作部署 2025 2026",
    "leader": "{query} 负责人 局长 主任 讲话 调研",
    "account": None,  # 使用 --account 模式
    "benchmark": "{query} 数字化 AI 标杆案例 示范",
}


def search(query: str, search_type: str = "article") -> dict:
    """单次搜索"""
    if search_type == "account":
        raw = search_weixin(query, detailed=True)
    else:
        template = QUERY_TEMPLATES.get(search_type, "{query}")
        enhanced_query = template.format(query=query)
        raw = search_weixin(enhanced_query, detailed=False)
    
    return json.loads(raw)


def customer_search(unit_name: str, industry: str = "", city: str = "") -> dict:
    """客户分析模式：一次搜索多个维度"""
    results = {}

    # 1. 单位最新动态
    print(f"🔍 [1/5] 搜索单位动态: {unit_name}", file=sys.stderr)
    results["unit_articles"] = search(f"{unit_name} 工作动态", "article")

    # 2. 负责人信息
    print(f"🔍 [2/5] 搜索负责人信息: {unit_name}", file=sys.stderr)
    results["leaders"] = search(f"{unit_name}", "leader")

    # 3. 行业趋势
    if industry:
        city_str = city if city else ""
        print(f"🔍 [3/5] 搜索行业趋势: {industry} {city_str}", file=sys.stderr)
        results["industry_articles"] = search(f"{industry} {city_str} 趋势", "article")

    # 4. 上级部署
    print(f"🔍 [4/5] 搜索上级部署: {unit_name}", file=sys.stderr)
    results["superior_dept"] = search(f"{unit_name} 考核 督查 通报", "policy")

    # 5. 标杆案例
    if industry:
        print(f"🔍 [5/5] 搜索标杆案例: {industry} AI", file=sys.stderr)
        results["benchmarks"] = search(f"{industry} {city_str}", "benchmark")

    return results


def main():
    parser = argparse.ArgumentParser(description="客户分析 - 混元联网搜索")
    parser.add_argument("query", nargs="?", help="搜索关键词")
    parser.add_argument("--type", choices=["article", "policy", "leader", "account", "benchmark"],
                        default="article", help="搜索类型")
    parser.add_argument("--customer", help="客户分析模式：输入单位名称")
    parser.add_argument("--industry", default="", help="客户所属行业")
    parser.add_argument("--city", default="", help="客户所在城市")

    args = parser.parse_args()

    if args.customer:
        results = customer_search(args.customer, args.industry, args.city)
        print(json.dumps(results, ensure_ascii=False, indent=2))
    elif args.query:
        result = search(args.query, args.type)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
