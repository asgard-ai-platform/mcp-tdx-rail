# MCP TDX Rail

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdx-rail)](https://pypi.org/project/mcp-tdx-rail/)
[![Python versions](https://img.shields.io/pypi/pyversions/mcp-tdx-rail)](https://pypi.org/project/mcp-tdx-rail/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-tdx-rail)](https://github.com/asgard-ai-platform/mcp-tdx-rail/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-tdx-rail)](https://github.com/asgard-ai-platform/mcp-tdx-rail/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-tdx-rail)](https://github.com/asgard-ai-platform/mcp-tdx-rail/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-tdx-rail)](https://github.com/asgard-ai-platform/mcp-tdx-rail/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-tdx-rail/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-tdx-rail/actions/workflows/publish.yml)

[繁體中文](README.zh-TW.md)

MCP Server for [TDX (Transport Data eXchange, 運輸資料流通服務平臺)](https://tdx.transportdata.tw/) — **Rail (TRA / THSR / Metro / Light Rail)**.

Rail transportation data — Taiwan Railway (TRA), High Speed Rail (THSR), Metro (Taipei/Kaohsiung/Taoyuan/Taichung MRT), Light Rail, Alishan Forest Railway. 77 tools for stations, schedules, real-time, fares, network topology.

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## What This Does

- **77 tools** exposed over MCP (stdio) that wrap the TDX (Transport Data eXchange) API
- Authenticates to TDX with OAuth2 client credentials (`TDX_CLIENT_ID` / `TDX_CLIENT_SECRET`)

### Use Cases

- **Find TRA train schedule** — `查台鐵時刻`
- **Last metro train** — `查捷運末班車`
- **THSR fare lookup** — `高鐵票價`

## Quick Start

### Install

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-tdx-rail.git
```

Or clone and install locally:

```bash
git clone https://github.com/asgard-ai-platform/mcp-tdx-rail.git
cd mcp-tdx-rail
uv venv && source .venv/bin/activate
uv pip install -e .
```

### Configure

1. Register at [TDX Portal](https://tdx.transportdata.tw/register)
2. Go to **會員中心 → API 金鑰** to obtain your `Client ID` / `Client Secret`
3. Set environment variables:

```bash
cp .env.example .env
# Edit .env:
# TDX_CLIENT_ID=your_client_id
# TDX_CLIENT_SECRET=your_client_secret
```

### Run

```bash
python mcp_server.py
```

### Use with Claude Code

After installing, register the server with the entry point `mcp-tdx-rail`:

```bash
claude mcp add --transport stdio tdx-rail -e TDX_CLIENT_ID=your_client_id -e TDX_CLIENT_SECRET=your_client_secret -- mcp-tdx-rail
```

### Use with Claude Desktop

Add to your `claude_desktop_config.json`:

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

## Tools (77)

This server exposes **77 tools** across the Rail (TRA / THSR / Metro / Light Rail) domain.

Run the server and use `tools/list` MCP method to enumerate them, or see [`mcp_server.py`](mcp_server.py) for the imported modules.

### Rail (77)

| Tool | Description |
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

## Testing

```bash
# E2E smoke test (requires real TDX credentials)
TDX_CLIENT_ID=xxx TDX_CLIENT_SECRET=yyy python tests/test_all_tools.py
```

## License

MIT — see [LICENSE](LICENSE)

## See Also

This server is one of several [scenario-focused TDX MCPs](https://github.com/asgard-ai-platform):

- [mcp-tdx-bus](https://github.com/asgard-ai-platform/mcp-tdx-bus) — 公車與客運
- [mcp-tdx-rail](https://github.com/asgard-ai-platform/mcp-tdx-rail) — 軌道運輸
- [mcp-tdx-tourism](https://github.com/asgard-ai-platform/mcp-tdx-tourism) — 觀光
- [mcp-tdx-traffic](https://github.com/asgard-ai-platform/mcp-tdx-traffic) — 路況與路網
- [mcp-tdx-mobility](https://github.com/asgard-ai-platform/mcp-tdx-mobility) — 停車/單車/充電
- [mcp-tdx-airport](https://github.com/asgard-ai-platform/mcp-tdx-airport) — 航空航運
- [mcp-tdx-meta](https://github.com/asgard-ai-platform/mcp-tdx-meta) — 綜合服務（GIS/MaaS/Geocoding 等）
