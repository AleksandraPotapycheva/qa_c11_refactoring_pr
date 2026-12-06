"""Тесты клиента API курьеров."""

import os
from pathlib import Path
import pytest
import requests
from dotenv import load_dotenv

from api_client import CourierAPIClient


@pytest.fixture
def client(fake_server):
    load_dotenv(Path(__file__).with_name(".env"))
    return CourierAPIClient(
        base_url=os.environ["API_BASE_URL"],
        auth_token=os.environ["AUTH_TOKEN"],
    )


@pytest.fixture
def new_courier_data():
    """Данные для создания нового курьера."""
    return {
        "first_name": "Мария",
        "last_name": "Сидорова",
        "phone": "+79997654321",
    }


class TestCourierAPIClient:
    def test_get_courier_by_id(self, client):
        courier = client.get_courier_by_id(1)

        assert courier["id"] == 1
        assert courier["first_name"] == "Иван"

    def test_create_courier(self, client, new_courier_data):
        result = client.create_courier(new_courier_data)

        assert "id" in result
        assert result["first_name"] == "Мария"

    def test_get_nonexistent_courier_raises(self, client):
        with pytest.raises(requests.exceptions.HTTPError) as error:
            client.get_courier_by_id(99999)

        assert error.value.response.status_code == 404

    def test_delete_courier(self, client):
        result = client.delete_courier(2)

        assert result == {"status": "deleted"}