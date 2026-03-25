# HarmonyOS Crash Analysis Report File Template

Use this template when writing a `.md` report file for the user.

Use this template only for supported crashes.
For excluded SDK / vendor crashes, do not generate a report file unless the user explicitly asks for a handoff artifact.

Recommended filename:

- `harmonyos_crash_analysis_report_<yyyy-mm-dd>.md`
- or `harmonyos_crash_analysis_report_<yyyy-mm-dd>_<topic>.md`

Template:

```md
# HarmonyOS 崩溃分析报告

## 基本信息

- 报告时间：
- 应用 / 模块：
- 进程：
- 设备 / 系统版本：
- 日志类型：
- 分析人：

## 崩溃概览

- 崩溃类型：
- 置信度：
- 可能出错的模块 / 组件：
- 可能触发路径：
- 直接阻塞点：
- 最终归属判断：

## 关键信息提取

### 关键日志

```text
[在这里粘贴 2-6 段关键日志或关键栈帧]
```

### 关键信息说明

- 日志 1 说明：
- 日志 2 说明：
- 日志 3 说明：

## 根因分析

### 假设 1

- 结论：
- 证据：
- 触发源 vs 直接阻塞点：
- 是否直接证据或推断：
- 对应线程 / 栈帧 / 组件：
- 官方依据：

### 假设 2

- 结论：
- 证据：
- 触发源 vs 直接阻塞点：
- 是否直接证据或推断：
- 对应线程 / 栈帧 / 组件：
- 官方依据：

### 假设 3

- 结论：
- 证据：
- 触发源 vs 直接阻塞点：
- 是否直接证据或推断：
- 对应线程 / 栈帧 / 组件：
- 官方依据：

## 官方文档依据

- 文档 1：
  - 链接：
  - 用到的规则 / 结论：
- 文档 2：
  - 链接：
  - 用到的规则 / 结论：

## 修复建议

### 建议优先处理项

1. 
2. 
3. 

### 建议排查代码点

- 
- 
- 

### 建议增加的保护措施

- 
- 
- 

## 还需要的材料

- 
- 
- 

## 最终判断

- 最可能根因：
- 最推荐下一步：
- 触发源：
- 直接阻塞点：
```
