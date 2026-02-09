# Documentação de uso JSONPlaceholder 
# https://jsonplaceholder.typicode.com/guide/ 

# curl:
# curl -X POST https://jsonplaceholder.typicode.com/posts \
#   -H "Content-Type: application/json \
#   -d '{
#     "title": "teste",
#     "body": "teste",
#     "userId": 1
#   }' 

import requests

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={
        "title": "teste",
        "body": "teste",
        "userId": 1
    }
)

print(response.status_code)
if response.status_code == 201:
    print(response.json()) 
else: 
    print(response.text)