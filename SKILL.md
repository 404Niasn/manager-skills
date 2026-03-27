---
name: customer-analysis
description: 客户分析Skill - 针对机关事业单位或企业进行行业深度分析，辅助商务沟通
metadata:
  tags: 客户分析, 行业研究, 政策解读, AI赋能, 商务沟通
---

## 概述

本技能用于对目标客户（机关事业单位/国企/民企）进行系统性的行业分析与沟通准备。通过多源公开信息采集、结构化分析引擎和话术建议生成，帮助用户快速了解客户所处行业全貌，为商务拜访和合作洽谈提供数据支撑。

## 适用场景

- 拜访前的客户背景调研
- 投标前的行业了解
- 推广AI产品/数字化方案前的需求分析
- 合作洽谈前的信息准备

## 使用方式

当用户提供一个单位名称并希望进行客户分析时，触发本技能。按以下流程执行：

1. **信息确认** → 确认单位名称、类型、行业等基本信息
2. **信息采集** → 按 [rules/information-collection.md](rules/information-collection.md) 执行多源采集（6通道并行）
   - 通道1-3：官方信息 + 行业政策 + 竞争同行（web_search）
   - 通道4：搜狗微信搜索（weixin-search skill）
   - 通道4B：混元联网搜索（scripts/hunyuan_search.py，腾讯生态深度检索）
   - 通道5：关键人物信息（web_search + 混元）
3. **结构化分析** → 按 [rules/analysis-engine.md](rules/analysis-engine.md) 执行6大板块分析
4. **报告生成** → 按 [rules/output-format.md](rules/output-format.md) 组装输出报告
5. **话术建议** → 按 [rules/communication-coaching.md](rules/communication-coaching.md) 生成沟通辅助

## 规则文件索引

| 文件 | 内容 |
|------|------|
| [rules/information-collection.md](rules/information-collection.md) | 信息采集规范：6大通道、采集目标、信息来源 |
| [rules/analysis-engine.md](rules/analysis-engine.md) | 分析引擎：6大板块的分析框架与输出结构 |
| [rules/output-format.md](rules/output-format.md) | 输出规范：报告结构模板、格式要求、撰写规范 |
| [rules/communication-coaching.md](rules/communication-coaching.md) | 沟通辅助：话术建议、破冰话题、避雷提示 |

## 脚本索引

| 文件 | 说明 |
|------|------|
| [scripts/hunyuan_search.py](scripts/hunyuan_search.py) | 混元联网搜索：微信公众号+腾讯生态内容检索 |

## 执行约束

- **仅使用公开信息**，不涉及个人隐私数据
- 每条关键结论必须**标注信息来源**（URL或文件名）
- 不确定的信息标注**"待确认"**
- 政策引用注明**文件名和发布日期**
- 采集到的信息需经过**用户确认/修正**后再进行深度分析
- 渐进式输出，先出单位画像，再逐步补充其他板块

## 环境依赖

| 依赖 | 说明 | 状态 |
|------|------|------|
| 腾讯云混元API | SecretId/SecretKey | ✅ 已内置（复用 weixin-search skill） |
| requests (Python) | HTTP请求库 | ✅ 已安装 |
| weixin-search skill | 搜狗微信搜索 + 混元搜索核心 | ✅ OpenClaw内置 |

## 版本信息

- 技能版本：v1.1
- 更新日志：v1.1 新增混元联网搜索通道（通道4B），增强公众号信息采集能力
- 适用区域：浙江省（可扩展至其他省份）
- 适用客户类型：机关事业单位、国企、民企
- 作者：张捷 浙江电信 （微信号:Jeffreyzhangjie）
