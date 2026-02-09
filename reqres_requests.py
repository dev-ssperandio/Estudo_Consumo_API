# Simula API corporativa
# Documentação de uso ReqRes
# https://reqres.in/

# curl:
# curl -X POST https://reqres.in/api/user \
#   -H "Content-Type: application/json" \
#   -d '{
#     "name": "Sidney",
#     "job": "Desenvolvedor Python"
#   }' 


import requests

response = requests.post(
    'https://reqres.in/api/users',
    json={
        "name": "Sidney",
        "job": "Desenvolvedor Python"
    }
)

print(response.status_code)
if response.status_code == 201:
    print(response.json()) 
else: 
    print(response.text)