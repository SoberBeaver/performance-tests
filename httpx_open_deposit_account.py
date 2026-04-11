import time
import httpx

# Данные для создания пользователя
create_user_payload = {
    "email": f"user.{time.time()}@example.com",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string",
    "phoneNumber": "string"
}

# Выполняем запрос на создание пользователя
create_user_response = httpx.post("http://localhost:8003/api/v1/users", json=create_user_payload)
create_user_response_data = create_user_response.json()

# Выполняем запрос на создание счёта
open_deposit_account_payload = {
  "userId": f"{create_user_response_data['user']['id']}",
}

post_open_deposit_account_response = httpx.post(
    "http://localhost:8003/api/v1/accounts/open-deposit-account", json=open_deposit_account_payload, timeout=10
)
post_open_deposit_account_response_data = post_open_deposit_account_response.json()

# Выводим полученные данные
print("Post open deposit account response:", post_open_deposit_account_response_data)
print("Status Code:", post_open_deposit_account_response.status_code)