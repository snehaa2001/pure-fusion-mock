import httpx
import logging
import time
from sqlalchemy.orm import Session
from .config import settings
from .models.fusion_log import FusionLog

logger = logging.getLogger(__name__)

class FusionClient:
    def __init__(self, db: Session):
        self.base_url = settings.FUSION_API_URL
        self.db = db

    async def create_volume(self, volume_data: dict) -> dict:
        url = f"{self.base_url}/v1/volumes"
        start_time = time.time()

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(url, json=volume_data)
                latency = (time.time() - start_time) * 1000

                self._log_request(
                    method="POST",
                    url=url,
                    request_body=str(volume_data),
                    response_status=response.status_code,
                    response_body=response.text,
                    latency_ms=latency
                )

                response.raise_for_status()
                return response.json()

        except httpx.HTTPStatusError as e:
            latency = (time.time() - start_time) * 1000
            self._log_request(
                method="POST",
                url=url,
                request_body=str(volume_data),
                response_status=e.response.status_code,
                response_body=e.response.text,
                error_message=str(e),
                latency_ms=latency
            )
            raise

        except Exception as e:
            latency = (time.time() - start_time) * 1000
            self._log_request(
                method="POST",
                url=url,
                request_body=str(volume_data),
                error_message=str(e),
                latency_ms=latency
            )
            raise

    async def get_volumes(self) -> list:
        url = f"{self.base_url}/v1/volumes"
        start_time = time.time()

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url)
                latency = (time.time() - start_time) * 1000

                self._log_request(
                    method="GET",
                    url=url,
                    response_status=response.status_code,
                    response_body=response.text,
                    latency_ms=latency
                )

                response.raise_for_status()
                return response.json()

        except Exception as e:
            latency = (time.time() - start_time) * 1000
            self._log_request(
                method="GET",
                url=url,
                error_message=str(e),
                latency_ms=latency
            )
            raise

    async def get_volume(self, volume_id: str) -> dict:
        url = f"{self.base_url}/v1/volumes/{volume_id}"
        start_time = time.time()

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url)
                latency = (time.time() - start_time) * 1000

                self._log_request(
                    method="GET",
                    url=url,
                    response_status=response.status_code,
                    response_body=response.text,
                    latency_ms=latency
                )

                response.raise_for_status()
                return response.json()

        except Exception as e:
            latency = (time.time() - start_time) * 1000
            self._log_request(
                method="GET",
                url=url,
                error_message=str(e),
                latency_ms=latency
            )
            raise

    async def delete_volume(self, volume_id: str) -> dict:
        url = f"{self.base_url}/v1/volumes/{volume_id}"
        start_time = time.time()

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.delete(url)
                latency = (time.time() - start_time) * 1000

                self._log_request(
                    method="DELETE",
                    url=url,
                    response_status=response.status_code,
                    response_body=response.text,
                    latency_ms=latency
                )

                response.raise_for_status()
                if response.status_code == 204:
                    return {"status": "deleted"}
                return response.json() if response.text else {"status": "deleted"}

        except Exception as e:
            latency = (time.time() - start_time) * 1000
            self._log_request(
                method="DELETE",
                url=url,
                error_message=str(e),
                latency_ms=latency
            )
            raise

    def _log_request(self, method: str, url: str, request_body: str = None,
                     response_status: int = None, response_body: str = None,
                     error_message: str = None, latency_ms: float = None):
        log_entry = FusionLog(
            request_method=method,
            request_url=url,
            request_body=request_body,
            response_status=response_status,
            response_body=response_body,
            error_message=error_message,
            latency_ms=latency_ms
        )
        self.db.add(log_entry)
        self.db.commit()

        logger.info(
            f"{method} {url} - Status: {response_status} - Latency: {latency_ms:.2f}ms"
        )
