import json
import urllib.parse
import urllib.request


def get_json(url: str, headers: dict | None = None, params: dict | None = None, timeout: int = 10) -> dict:
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    request = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = response.read().decode("utf-8")
    return json.loads(data)


def safe_get_json(
    url: str, headers: dict | None = None, params: dict | None = None, timeout: int = 10
) -> tuple[dict | None, str | None]:
    try:
        data = get_json(url, headers=headers, params=params, timeout=timeout)
        return data, None
    except Exception as exc:  # noqa: BLE001 - keep parody bot resilient
        return None, str(exc)
