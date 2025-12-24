from typing import Optional, Dict, Any

import requests


class YaDiskClient:
    BASE_URL = "https://cloud-api.yandex.net/v1/disk"

    def __init__(self, token, timeout=30.0) -> None:
        self._timeout = timeout
        self._session = requests.Session()
        self._session.headers.update({"Authorization": f"OAuth {token}"})

    def mkdir(self, path) -> None:
        url = f"{self.BASE_URL}/resources"
        resp = self._session.put(url, params={"path": path}, timeout=self._timeout)
        if resp.status_code == 201:
            return
        if resp.status_code == 409:
            return
        return None

    def upload_by_url(self, source_url, dest_path):
        url = f"{self.BASE_URL}/resources/upload"
        resp = self._session.post(
            url,
            params={
                "url": source_url,
                "path": dest_path,
                "disable_redirects": "false"
            },
            timeout=self._timeout
        )
        data = resp.json()
        href = data.get("href")
        return str(href)

    def get_meta(self, path: str, fields: Optional[str] = None) -> Dict[str, Any]:
        url = f"{self.BASE_URL}/resources"
        params = {"path": path}
        if fields:
            params["fields"] = fields

        resp = self._session.get(url, params=params, timeout=self._timeout)
        return resp.json()
