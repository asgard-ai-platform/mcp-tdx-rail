"""
TDX 公共運輸 — 軌道工具模組

涵蓋：
- v2 Metro 捷運（TRTC/KRTC/TYMC/TMRT/KLRT） (1-24)
- v2 THSR 高鐵 (25-42)
- v2/v3 TRA 臺鐵 (43-70)
- v3 AFR 阿里山林鐵 (71-83)
- v2 Rail 共用（業者/站間距離/OD距離） (84-88)
- v2 Historical Rail (via service param)

共 88 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

_ODATA_FIELDS = [
    ("top", "$top"), ("skip", "$skip"), ("select", "$select"),
    ("filter_expr", "$filter"), ("orderby", "$orderby"),
]


def _odata(top=None, skip=None, select=None, filter_expr=None, orderby=None):
    return dict(top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


def _metro(resource, system, *, service="basic", **kw):
    path = f"/v2/Rail/Metro/{resource}/{system}"
    return api_get(path, service=service, **_odata(**kw))


def _thsr(resource, *, suffix="", service="basic", **kw):
    path = f"/v2/Rail/THSR/{resource}{suffix}"
    return api_get(path, service=service, **_odata(**kw))


def _tra_v2(resource, *, suffix="", service="basic", **kw):
    path = f"/v2/Rail/TRA/{resource}{suffix}"
    return api_get(path, service=service, **_odata(**kw))


def _tra_v3(resource, *, suffix="", service="basic", **kw):
    path = f"/v3/Rail/TRA/{resource}{suffix}"
    return api_get(path, service=service, **_odata(**kw))


def _afr(resource, *, suffix="", service="basic", **kw):
    path = f"/v3/Rail/AFR/{resource}{suffix}"
    return api_get(path, service=service, **_odata(**kw))


# ===========================================================================
# Metro 捷運 (tools 1-24)
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_line(
    system: str = Field(description="捷運系統代碼 (TRTC/KRTC/TYMC/TMRT/KLRT)"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運路線資料。"""
    return _metro("Line", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_station(
    system: str = Field(description="捷運系統代碼"),
    near_by: Optional[str] = Field(default=None, description="附近查詢 lat,lon,dist_m"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運車站資料。支援附近查詢。"""
    if near_by:
        parts = [p.strip() for p in near_by.split(",")]
        params = {"$spatialFilter": f"nearby({parts[0]},{parts[1]},{parts[2] if len(parts)>2 else '500'})"}
        return api_get("/v2/Rail/Metro/Station/NearBy", service=service, params=params,
                       top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    return _metro("Station", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_station_exit(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運車站出口資料。"""
    return _metro("StationExit", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_station_facility(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運車站設施資料（電梯、電扶梯等）。"""
    return _metro("StationFacility", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_station_of_line(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運路線車站資料。"""
    return _metro("StationOfLine", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_station_of_route(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運營運路線車站序。"""
    return _metro("StationOfRoute", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_route(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運營運路線資料。"""
    return _metro("Route", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_shape(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運路線線型 GIS 資料。"""
    return _metro("Shape", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_network(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運路網資料。"""
    return _metro("Network", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_station_timetable(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運車站時刻表。"""
    return _metro("StationTimeTable", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_frequency(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運班距資料。"""
    return _metro("Frequency", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_first_last_timetable(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運首末班車時刻。"""
    return _metro("FirstLastTimetable", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_od_fare(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運起迄站票價。"""
    return _metro("ODFare", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_s2s_travel_time(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運站間旅行時間。"""
    return _metro("S2STravelTime", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_live_board(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運車站看板動態。"""
    return _metro("LiveBoard", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_live_position(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運列車即時位置。"""
    return _metro("LivePosition", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_news(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運最新消息。"""
    return _metro("News", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_alert(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運通阻資訊。"""
    return _metro("Alert", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_line_transfer(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運路線轉乘資訊。"""
    return _metro("LineTransfer", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_station_transfer(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運車站轉乘資訊。"""
    return _metro("StationTransfer", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_transfer_stations(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運轉乘站位資料。"""
    return _metro("TransferStations", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_station_platform(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運車站月台資訊。"""
    return _metro("StationPlatform", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_metro_stopping_pattern(
    system: str = Field(description="捷運系統代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得捷運停靠站型式。"""
    return _metro("StoppingPattern", system, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# THSR 高鐵 (tools 25-42)
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_station(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵車站資料。"""
    return _thsr("Station", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_station_exit(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵車站出口資料。"""
    return _thsr("StationExit", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_station_of_line(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵路線車站。"""
    return _thsr("StationOfLine", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_shape(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵路線線型 GIS 資料。"""
    return _thsr("Shape", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_od_fare(
    origin_station_id: Optional[str] = Field(default=None, description="起站ID"),
    destination_station_id: Optional[str] = Field(default=None, description="迄站ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵起迄站票價。可指定起迄站或取得全部。"""
    suffix = f"/{origin_station_id}/to/{destination_station_id}" if origin_station_id and destination_station_id else ""
    return _thsr("ODFare", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_general_timetable(
    train_no: Optional[str] = Field(default=None, description="車次號碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵定期時刻表。可依車次篩選。"""
    suffix = f"/TrainNo/{train_no}" if train_no else ""
    return _thsr("GeneralTimetable", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_daily_timetable(
    train_date: Optional[str] = Field(default=None, description="行駛日期 YYYY-MM-DD"),
    train_no: Optional[str] = Field(default=None, description="車次號碼"),
    origin_station_id: Optional[str] = Field(default=None, description="起站ID（需同時提供迄站和日期）"),
    destination_station_id: Optional[str] = Field(default=None, description="迄站ID"),
    station_id: Optional[str] = Field(default=None, description="車站ID（查該站時刻）"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵每日時刻表。支援依日期/車次/起迄站/車站查詢。不帶參數查今日。"""
    if origin_station_id and destination_station_id and train_date:
        suffix = f"/OD/{origin_station_id}/to/{destination_station_id}/{train_date}"
    elif station_id and train_date:
        suffix = f"/Station/{station_id}/{train_date}"
    elif train_no and train_date:
        suffix = f"/TrainNo/{train_no}/TrainDate/{train_date}"
    elif train_no:
        suffix = f"/Today/TrainNo/{train_no}"
    elif train_date:
        suffix = f"/TrainDate/{train_date}"
    else:
        suffix = "/Today"
    return _thsr("DailyTimetable", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_daily_timetable_dates(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵有效時刻表日期範圍。"""
    return _thsr("DailyTimetable", suffix="/TrainDates", service=service, top=top, skip=skip)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_daily_train_info(
    train_date: Optional[str] = Field(default=None, description="行駛日期 YYYY-MM-DD"),
    train_no: Optional[str] = Field(default=None, description="車次號碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵每日車次資訊。"""
    if train_no and train_date:
        suffix = f"/TrainNo/{train_no}/TrainDate/{train_date}"
    elif train_no:
        suffix = f"/Today/TrainNo/{train_no}"
    elif train_date:
        suffix = f"/TrainDate/{train_date}"
    else:
        suffix = "/Today"
    return _thsr("DailyTrainInfo", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_available_seat(
    train_date: Optional[str] = Field(default=None, description="行駛日期 YYYY-MM-DD"),
    origin_station_id: Optional[str] = Field(default=None, description="起站ID"),
    destination_station_id: Optional[str] = Field(default=None, description="迄站ID"),
    train_no: Optional[str] = Field(default=None, description="車次號碼"),
    station_id: Optional[str] = Field(default=None, description="車站ID（即時看板）"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵對號座剩餘座位。支援依起迄站/車次/車站查詢。"""
    if station_id:
        return api_get(f"/v2/Rail/THSR/AvailableSeatStatusList/{station_id}", service=service,
                       top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    if origin_station_id and destination_station_id and train_date and train_no:
        path = f"/v2/Rail/THSR/AvailableSeatStatus/Train/OD/{origin_station_id}/to/{destination_station_id}/TrainDate/{train_date}/TrainNo/{train_no}"
    elif origin_station_id and destination_station_id and train_date:
        path = f"/v2/Rail/THSR/AvailableSeatStatus/Train/OD/{origin_station_id}/to/{destination_station_id}/TrainDate/{train_date}"
    elif train_date:
        path = f"/v2/Rail/THSR/AvailableSeatStatus/Train/OD/TrainDate/{train_date}"
    else:
        path = "/v2/Rail/THSR/AvailableSeatStatusList"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_available_seat_leg(
    train_date: Optional[str] = Field(default=None, description="行駛日期 YYYY-MM-DD"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵各站間座位狀態（逐站段 Leg）。"""
    suffix = f"/TrainDate/{train_date}" if train_date else "/Today"
    return api_get(f"/v2/Rail/THSR/AvailableSeatStatus/Train/Leg{suffix}", service=service,
                   top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_free_seating_car(
    train_date: Optional[str] = Field(default=None, description="行駛日期 YYYY-MM-DD"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵每日自由座車廂配置。"""
    suffix = f"/TrainDate/{train_date}" if train_date else "/Today"
    return _thsr("DailyFreeSeatingCar", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_news(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵最新消息。"""
    return _thsr("News", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_thsr_alert(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得高鐵營運通阻資訊。"""
    return _thsr("AlertInfo", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# TRA 臺鐵 v2+v3 (tools 43-70)
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_station(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵車站資料（v3）。"""
    return _tra_v3("Station", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_station_exit(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵車站出口資料（v3）。"""
    return _tra_v3("StationExit", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_station_facility(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵車站設施（v3）。"""
    return _tra_v3("StationFacility", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_line(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵路線資料（v3）。"""
    return _tra_v3("Line", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_line_network(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵路線網路（v3）。"""
    return _tra_v3("LineNetwork", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_line_transfer(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵路線轉乘資料（v3）。"""
    return _tra_v3("LineTransfer", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_network(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵路網資料（v3）。"""
    return _tra_v3("Network", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_station_of_line(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵路線車站序（v3）。"""
    return _tra_v3("StationOfLine", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_station_transfer(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵車站轉乘資料（v3）。"""
    return _tra_v3("StationTransfer", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_shape(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵路線線型 GIS（v3）。"""
    return _tra_v3("Shape", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_train_type(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵車種資料（v3）。"""
    return _tra_v3("TrainType", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_operator(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵營運業者資料（v3）。"""
    return _tra_v3("Operator", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_od_fare(
    origin_station_id: Optional[str] = Field(default=None, description="起站ID"),
    destination_station_id: Optional[str] = Field(default=None, description="迄站ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵起迄站票價（v3）。可指定起迄站或全部。"""
    suffix = f"/{origin_station_id}/to/{destination_station_id}" if origin_station_id and destination_station_id else ""
    return _tra_v3("ODFare", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_general_train_timetable(
    train_no: Optional[str] = Field(default=None, description="車次號碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵定期列車時刻表（v3）。可依車次篩選。"""
    suffix = f"/TrainNo/{train_no}" if train_no else ""
    return _tra_v3("GeneralTrainTimetable", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_general_station_timetable(
    station_id: Optional[str] = Field(default=None, description="車站ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵定期站別時刻表（v3）。可依車站篩選。"""
    suffix = f"/Station/{station_id}" if station_id else ""
    return _tra_v3("GeneralStationTimetable", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_specific_train_timetable(
    train_no: Optional[str] = Field(default=None, description="車次號碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵特殊列車時刻表（v3）。"""
    suffix = f"/TrainNo/{train_no}" if train_no else ""
    return _tra_v3("SpecificTrainTimetable", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_daily_train_timetable(
    train_date: Optional[str] = Field(default=None, description="行駛日期 YYYY-MM-DD"),
    train_no: Optional[str] = Field(default=None, description="車次號碼"),
    origin_station_id: Optional[str] = Field(default=None, description="起站ID"),
    destination_station_id: Optional[str] = Field(default=None, description="迄站ID"),
    inclusive: bool = Field(default=False, description="OD查詢是否包含中途站 (True=Inclusive)"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵每日列車時刻表（v3）。支援車次/OD/日期查詢。"""
    if origin_station_id and destination_station_id and train_date:
        inc = "/Inclusive" if inclusive else ""
        suffix = f"/OD{inc}/{origin_station_id}/to/{destination_station_id}/{train_date}"
    elif train_no and train_date:
        suffix = f"/TrainNo/{train_no}"  # v3 doesn't have /TrainDate in path for this
    elif train_no:
        suffix = f"/Today/TrainNo/{train_no}"
    elif train_date:
        suffix = f"/TrainDate/{train_date}"
    else:
        suffix = "/Today"
    return _tra_v3("DailyTrainTimetable", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_daily_train_timetable_dates(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵有效時刻表日期範圍（v3）。"""
    return _tra_v3("DailyTrainTimetable", suffix="/TrainDates", service=service, top=top, skip=skip)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_daily_station_timetable(
    train_date: Optional[str] = Field(default=None, description="行駛日期 YYYY-MM-DD"),
    station_id: Optional[str] = Field(default=None, description="車站ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵每日站別時刻表（v3）。"""
    if station_id:
        suffix = f"/Today/Station/{station_id}"
    elif train_date:
        suffix = f"/TrainDate/{train_date}"
    else:
        suffix = "/Today"
    return _tra_v3("DailyStationTimetable", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_station_live_board(
    station_id: Optional[str] = Field(default=None, description="車站ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵車站即時看板（v3）。"""
    suffix = f"/Station/{station_id}" if station_id else ""
    return _tra_v3("StationLiveBoard", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_train_live_board(
    train_no: Optional[str] = Field(default=None, description="車次號碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵列車即時看板（v3）。"""
    suffix = f"/TrainNo/{train_no}" if train_no else ""
    return _tra_v3("TrainLiveBoard", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_live_train_delay(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵列車即時誤點資訊（v2）。"""
    return _tra_v2("LiveTrainDelay", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_news(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵最新消息（v3）。"""
    return _tra_v3("News", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_alert(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵通阻資訊（v3）。"""
    return _tra_v3("Alert", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_tra_general_train_info(
    train_no: Optional[str] = Field(default=None, description="車次號碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得臺鐵車次資訊（v2）。"""
    suffix = f"/TrainNo/{train_no}" if train_no else ""
    return _tra_v2("GeneralTrainInfo", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# AFR 阿里山林鐵 v3 (tools 71-83)
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_station(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵車站資料。"""
    return _afr("Station", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_line(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵路線資料。"""
    return _afr("Line", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_network(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵路網資料。"""
    return _afr("Network", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_route(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵營運路線。"""
    return _afr("Route", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_station_of_line(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵路線車站序。"""
    return _afr("StationOfLine", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_station_of_route(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵營運路線車站序。"""
    return _afr("StationOfRoute", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_shape(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵路線線型 GIS。"""
    return _afr("Shape", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_train_type(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵車種資料。"""
    return _afr("TrainType", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_general_train_timetable(
    train_no: Optional[str] = Field(default=None, description="車次號碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵定期時刻表。"""
    suffix = f"/TrainNo/{train_no}" if train_no else ""
    return _afr("GeneralTrainTimetable", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_od_fare(
    origin_station_id: Optional[str] = Field(default=None, description="起站ID"),
    destination_station_id: Optional[str] = Field(default=None, description="迄站ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵起迄站票價。"""
    suffix = f"/{origin_station_id}/to/{destination_station_id}" if origin_station_id and destination_station_id else ""
    return _afr("ODFare", suffix=suffix, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_operator(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵營運業者。"""
    return _afr("Operator", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_afr_news(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得阿里山林鐵最新消息。"""
    return _afr("News", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# Rail 共用 (tools 84-88)
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_rail_operator(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得軌道營運業者總覽。"""
    return api_get("/v2/Rail/Operator", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_rail_od_distance(
    system: str = Field(description="軌道系統代碼 (e.g. TRTC, TRA, THSR)"),
    origin_station_name: Optional[str] = Field(default=None, description="起站名稱"),
    destination_station_name: Optional[str] = Field(default=None, description="迄站名稱"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得軌道起迄站距離。可指定起迄站名稱或取得全部。"""
    if origin_station_name and destination_station_name:
        path = f"/v2/Rail/ODDistance/{system}/{origin_station_name}/to/{destination_station_name}"
    else:
        path = f"/v2/Rail/ODDistance/{system}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_rail_s2s_distance(
    system: str = Field(description="軌道系統代碼 (e.g. TRTC, TRA, THSR)"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得軌道站間距離。"""
    return api_get(f"/v2/Rail/S2SDistance/{system}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
