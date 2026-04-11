from typing import TypedDict

from httpx import Response

from clients.http.client import HTTPClient


class CreateCardRequestDict(TypedDict):
    """
    Структура данных для заведения новой карты.
    """
    userId: str
    accountId: str


class CardsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/cards сервиса http-gateway.
    """

    def issue_virtual_card_api(self, request: CreateCardRequestDict) -> Response:
        """
        Завести виртуальную карту.

        :param request: Словарь с данными пользователя и счёта.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/cards/issue-virtual-card", json=request)

    def issue_physical_card_api(self, request: CreateCardRequestDict) -> Response:
        """
        Завести физическую карту.

        :param request: Словарь с данными пользователя и счёта.
        :return: Ответ от сервера (объект httpx.Response).
        """
        return self.post("/api/v1/cards/issue-physical-card", json=request)
