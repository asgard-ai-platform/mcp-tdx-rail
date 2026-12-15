# mcp-tdx-rail

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdx-rail)](https://pypi.org/project/mcp-tdx-rail/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-tdx-rail)](https://pypi.org/project/mcp-tdx-rail/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-tdx-rail)](https://github.com/asgard-ai-platform/mcp-tdx-rail/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-tdx-rail/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-tdx-rail/actions/workflows/publish.yml)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

[TDX 運輸資料流通服務平臺](https://tdx.transportdata.tw/) MCP Server — **軌道運輸（台鐵/高鐵/捷運/輕軌）**。

軌道運輸資料 — 台鐵 (TRA)、高鐵 (THSR)、捷運（北捷/高捷/桃捷/中捷）、輕軌、阿里山林鐵。共 77 個工具涵蓋車站、時刻表、即時動態、票價、路網拓撲。

[English](README.md)

[Asgard AI Platform](https://github.com/asgard-ai-platform) 開源生態系的一部分。

## 使用情境

- **查台鐵時刻** — `Find TRA train schedule`
- **查捷運末班車** — `Last metro train`
- **高鐵票價** — `THSR fare lookup`

## 快速開始

### 安裝

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-tdx-rail.git
```

或 clone 後在本機安裝：

```bash
git clone https://github.com/asgard-ai-platform/mcp-tdx-rail.git
cd mcp-tdx-rail
uv venv && source .venv/bin/activate
uv pip install -e .
```

### 設定

1. 至 [TDX 註冊頁](https://tdx.transportdata.tw/register) 註冊會員
2. 進入「會員中心 → API 金鑰」取得 `Client ID` / `Client Secret`
3. 設定環境變數：

```bash
cp .env.example .env
# Edit .env:
# TDX_CLIENT_ID=your_client_id
# TDX_CLIENT_SECRET=your_client_secret
```

### 啟動

```bash
python mcp_server.py
```

### 搭配 Claude Code 使用

安裝後，以入口指令 `mcp-tdx-rail` 註冊 server：

```bash
claude mcp add --transport stdio tdx-rail -e TDX_CLIENT_ID=your_client_id -e TDX_CLIENT_SECRET=your_client_secret -- mcp-tdx-rail
```

### 搭配 Claude Desktop 使用

加入 `claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "tdx-rail": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-tdx-rail.git", "mcp-tdx-rail"],
      "env": {
        "TDX_CLIENT_ID": "your_client_id",
        "TDX_CLIENT_SECRET": "your_client_secret"
      }
    }
  }
}
```

## 工具（77）

本 server 提供 **77 個工具**，涵蓋 軌道運輸（台鐵/高鐵/捷運/輕軌） 範疇。

啟動 server 後可透過 MCP 的 `tools/list` 方法列舉，或參考 [`mcp_server.py`](mcp_server.py) 中匯入的模組。

### Rail (77)

| 工具 | 說明 |
|------|-------------|
| `get_metro_line` | 取得捷運路線資料。 |
| `get_metro_station` | 取得捷運車站資料。支援附近查詢。 |
| `get_metro_station_exit` | 取得捷運車站出口資料。 |
| `get_metro_station_facility` | 取得捷運車站設施資料（電梯、電扶梯等）。 |
| `get_metro_station_of_line` | 取得捷運路線車站資料。 |
| `get_metro_station_of_route` | 取得捷運營運路線車站序。 |
| `get_metro_route` | 取得捷運營運路線資料。 |
| `get_metro_shape` | 取得捷運路線線型 GIS 資料。 |
| `get_metro_network` | 取得捷運路網資料。 |
| `get_metro_station_timetable` | 取得捷運車站時刻表。 |
| `get_metro_frequency` | 取得捷運班距資料。 |
| `get_metro_first_last_timetable` | 取得捷運首末班車時刻。 |
| `get_metro_od_fare` | 取得捷運起迄站票價。 |
| `get_metro_s2s_travel_time` | 取得捷運站間旅行時間。 |
| `get_metro_live_board` | 取得捷運車站看板動態。 |
| `get_metro_live_position` | 取得捷運列車即時位置。 |
| `get_metro_news` | 取得捷運最新消息。 |
| `get_metro_alert` | 取得捷運通阻資訊。 |
| `get_metro_line_transfer` | 取得捷運路線轉乘資訊。 |
| `get_metro_station_transfer` | 取得捷運車站轉乘資訊。 |
| `get_metro_transfer_stations` | 取得捷運轉乘站位資料。 |
| `get_metro_station_platform` | 取得捷運車站月台資訊。 |
| `get_metro_stopping_pattern` | 取得捷運停靠站型式。 |
| `get_thsr_station` | 取得高鐵車站資料。 |
| `get_thsr_station_exit` | 取得高鐵車站出口資料。 |
| `get_thsr_station_of_line` | 取得高鐵路線車站。 |
| `get_thsr_shape` | 取得高鐵路線線型 GIS 資料。 |
| `get_thsr_od_fare` | 取得高鐵起迄站票價。可指定起迄站或取得全部。 |
| `get_thsr_general_timetable` | 取得高鐵定期時刻表。可依車次篩選。 |
| `get_thsr_daily_timetable` | 取得高鐵每日時刻表。支援依日期/車次/起迄站/車站查詢。不帶參數查今日。 |
| `get_thsr_daily_timetable_dates` | 取得高鐵有效時刻表日期範圍。 |
| `get_thsr_daily_train_info` | 取得高鐵每日車次資訊。 |
| `get_thsr_available_seat` | 取得高鐵對號座剩餘座位。支援依起迄站/車次/車站查詢。 |
| `get_thsr_available_seat_leg` | 取得高鐵各站間座位狀態（逐站段 Leg）。 |
| `get_thsr_free_seating_car` | 取得高鐵每日自由座車廂配置。 |
| `get_thsr_news` | 取得高鐵最新消息。 |
| `get_thsr_alert` | 取得高鐵營運通阻資訊。 |
| `get_tra_station` | 取得臺鐵車站資料（v3）。 |
| `get_tra_station_exit` | 取得臺鐵車站出口資料（v3）。 |
| `get_tra_station_facility` | 取得臺鐵車站設施（v3）。 |
| `get_tra_line` | 取得臺鐵路線資料（v3）。 |
| `get_tra_line_network` | 取得臺鐵路線網路（v3）。 |
| `get_tra_line_transfer` | 取得臺鐵路線轉乘資料（v3）。 |
| `get_tra_network` | 取得臺鐵路網資料（v3）。 |
| `get_tra_station_of_line` | 取得臺鐵路線車站序（v3）。 |
| `get_tra_station_transfer` | 取得臺鐵車站轉乘資料（v3）。 |
| `get_tra_shape` | 取得臺鐵路線線型 GIS（v3）。 |
| `get_tra_train_type` | 取得臺鐵車種資料（v3）。 |
| `get_tra_operator` | 取得臺鐵營運業者資料（v3）。 |
| `get_tra_od_fare` | 取得臺鐵起迄站票價（v3）。可指定起迄站或全部。 |
| `get_tra_general_train_timetable` | 取得臺鐵定期列車時刻表（v3）。可依車次篩選。 |
| `get_tra_general_station_timetable` | 取得臺鐵定期站別時刻表（v3）。可依車站篩選。 |
| `get_tra_specific_train_timetable` | 取得臺鐵特殊列車時刻表（v3）。 |
| `get_tra_daily_train_timetable` | 取得臺鐵每日列車時刻表（v3）。支援車次/OD/日期查詢。 |
| `get_tra_daily_train_timetable_dates` | 取得臺鐵有效時刻表日期範圍（v3）。 |
| `get_tra_daily_station_timetable` | 取得臺鐵每日站別時刻表（v3）。 |
| `get_tra_station_live_board` | 取得臺鐵車站即時看板（v3）。 |
| `get_tra_train_live_board` | 取得臺鐵列車即時看板（v3）。 |
| `get_tra_live_train_delay` | 取得臺鐵列車即時誤點資訊（v2）。 |
| `get_tra_news` | 取得臺鐵最新消息（v3）。 |
| `get_tra_alert` | 取得臺鐵通阻資訊（v3）。 |
| `get_tra_general_train_info` | 取得臺鐵車次資訊（v2）。 |
| `get_afr_station` | 取得阿里山林鐵車站資料。 |
| `get_afr_line` | 取得阿里山林鐵路線資料。 |
| `get_afr_network` | 取得阿里山林鐵路網資料。 |
| `get_afr_route` | 取得阿里山林鐵營運路線。 |
| `get_afr_station_of_line` | 取得阿里山林鐵路線車站序。 |
| `get_afr_station_of_route` | 取得阿里山林鐵營運路線車站序。 |
| `get_afr_shape` | 取得阿里山林鐵路線線型 GIS。 |
| `get_afr_train_type` | 取得阿里山林鐵車種資料。 |
| `get_afr_general_train_timetable` | 取得阿里山林鐵定期時刻表。 |
| `get_afr_od_fare` | 取得阿里山林鐵起迄站票價。 |
| `get_afr_operator` | 取得阿里山林鐵營運業者。 |
| `get_afr_news` | 取得阿里山林鐵最新消息。 |
| `get_rail_operator` | 取得軌道營運業者總覽。 |
| `get_rail_od_distance` | 取得軌道起迄站距離。可指定起迄站名稱或取得全部。 |
| `get_rail_s2s_distance` | 取得軌道站間距離。 |

## 測試

```bash
# E2E 煙霧測試（需真實 TDX 憑證）
TDX_CLIENT_ID=xxx TDX_CLIENT_SECRET=yyy python tests/test_all_tools.py
```

## 授權

MIT — 詳見 [LICENSE](LICENSE)

## 相關套件

本 server 是一系列以情境為導向的 TDX MCP 之一：

- [mcp-tdx-bus](https://github.com/asgard-ai-platform/mcp-tdx-bus) — 公車與客運
- [mcp-tdx-rail](https://github.com/asgard-ai-platform/mcp-tdx-rail) — 軌道運輸
- [mcp-tdx-tourism](https://github.com/asgard-ai-platform/mcp-tdx-tourism) — 觀光
- [mcp-tdx-traffic](https://github.com/asgard-ai-platform/mcp-tdx-traffic) — 路況與路網
- [mcp-tdx-mobility](https://github.com/asgard-ai-platform/mcp-tdx-mobility) — 停車/單車/充電
- [mcp-tdx-airport](https://github.com/asgard-ai-platform/mcp-tdx-airport) — 航空航運
- [mcp-tdx-meta](https://github.com/asgard-ai-platform/mcp-tdx-meta) — 綜合服務（GIS/MaaS/Geocoding 等）
