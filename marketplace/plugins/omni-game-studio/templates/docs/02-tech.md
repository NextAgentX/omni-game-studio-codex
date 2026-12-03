# 技术方案

> 由对应引擎工程师填写（Cocos、Unity、Godot 或 Unreal）。数据必须来自实测，不写"应该没问题"。

## 前提确认

[TODO] 引擎与精确版本、目标平台清单、目标机型下限、工程状态（新建 / 存量改造）。

## 架构方案

[TODO] 目录结构树 + 模块职责 + 依赖方向（禁止反向依赖）。

```
assets/ 或 Assets/
├── [TODO]
```

## 在线与质量能力边界（适用时）

| 能力 | 是否需要 | 技能/角色 | 权威状态或数据源 | 设计工件 | 实际验证状态 |
|---|---|---|---|---|---|
| 实时多人拓扑与状态同步 | [TODO] | `game-networking-design` / `game-network-architect` | [TODO] | `docs/13-networking.md` | NOT ASSESSED |
| 持久化后端与事务 | [TODO] | `game-online-backend` / `game-backend-architect` | [TODO] | `docs/19-online-backend.md` | NOT ASSESSED |
| 遥测采集与送达 | [TODO] | `game-telemetry-engineering` / `game-telemetry-engineer` | [TODO] | `docs/18-telemetry.md` | NOT ASSESSED |
| 账号安全与滥用处置 | [TODO] | `game-account-security` / `game-security-engineer` | [TODO] | `docs/20-security-anticheat.md` | NOT ASSESSED |
| 可访问性与辅助设置 | [TODO] | `game-accessibility` / `game-accessibility-specialist` | [TODO] | `docs/21-accessibility.md` | NOT ASSESSED |

只填写产品实际需要的能力；“文档已设计”不等于服务已部署、事件已接收或代表性玩家已完成核心路径。

## 性能与包体现状

[TODO] 没有剖析数据就不要填这一节。

| 指标 | 当前值 | 目标值 | 差距 | 测量方式 |
|------|--------|--------|------|---------|
| 首包体积 | | | | |
| DrawCall | | | | |
| 内存峰值 | | | | |
| 首屏耗时 | | | | |
| 低端机帧率 | | | | |

## 优化清单

[TODO] 按 ROI 排序，每条标收益 / 成本 / 风险。

| # | 动作 | 预期收益 | 改动成本 | 风险 |
|---|------|---------|---------|------|
| 1 | [TODO] | | | |

## 分平台构建配置

[TODO]

| 平台 | 构建目标 | 纹理格式 | 分包策略 | 特殊配置 |
|------|---------|---------|---------|---------|
| [TODO] | | | | |

## 验收指标与测法

[TODO] 每个指标写清用什么工具、在哪台设备、怎么复现。

## 已知风险

[TODO]
