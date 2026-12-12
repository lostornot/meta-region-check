# Meta Region Check

轻量级 Meta 地区检测工具，用于检查 VPS 或代理出口是否存在 Meta「送中」现象。支持 **Meta Legal 和 Instagram 双重检测**，分别获取 IPv4、IPv6 的地区结果，无需登录、Cookie 或 API Key。

## 一键检测

在安装了 Python 3 和 curl 的 VPS 上直接运行，无需克隆仓库或安装额外依赖：

```bash
curl -fsSL https://raw.githubusercontent.com/lostornot/meta-region-check/main/meta-region-check.py | python3
```

默认同时检测 Meta Legal 和 Instagram 的 IPv4、IPv6 地区。

输出示例（仅供参考）：

```text
legal      IPv4  US
legal      IPv6  HK
instagram  IPv4  CN
instagram  IPv6  HK
```

## 可选参数

```bash
# 仅检测 Meta Legal
curl -fsSL https://raw.githubusercontent.com/lostornot/meta-region-check/main/meta-region-check.py | python3 - --method legal

# 仅检测 Instagram
curl -fsSL https://raw.githubusercontent.com/lostornot/meta-region-check/main/meta-region-check.py | python3 - --method instagram

# 仅检测 IPv4
curl -fsSL https://raw.githubusercontent.com/lostornot/meta-region-check/main/meta-region-check.py | python3 - --family 4

# JSON 输出，方便接入监控或自动化任务
curl -fsSL https://raw.githubusercontent.com/lostornot/meta-region-check/main/meta-region-check.py | python3 - --json
```

也可以先下载脚本，审阅后再运行：

```bash
curl -fsSLO https://raw.githubusercontent.com/lostornot/meta-region-check/main/meta-region-check.py
python3 meta-region-check.py
```

## 检测原理

| 方法 | 检测来源 | 地区字段 |
| --- | --- | --- |
| Meta Legal | `https://www.meta.com/legal/` | `DollyLocalizationConfig.country` |
| Instagram | `https://www.instagram.com/accounts/signup/phone/` | `PolarisSiteData.country_code` |

脚本通过 curl 分别发起 IPv4 和 IPv6 请求，并从公开页面中提取国家或地区代码。检测会绕过 curl 的本地代理配置，但仍受系统路由、WARP 等实际出站路径影响，请在需要检测的出口机器上运行。

## 如何理解结果

- `CN`：该检测来源返回中国大陆地区，可作为「送中」的参考信号。
- `US`、`HK` 等：该检测来源返回对应国家或地区。
- `unknown`：请求失败、地区字段缺失或不唯一、异常跳转等情况，不代表送中，也不代表未送中。

Meta Legal 与 Instagram 的地区结果可能不一致，这正是同时提供两种检测方法的原因。两者均为非官方地区检测信号，不等同于 Meta 账号地区、产品可用性或统一的 Meta GeoIP 数据库；页面及字段也可能随时变化。

## 许可证

[MIT License](LICENSE)
