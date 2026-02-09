import requests

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={}
)

print('status:', response.status_code)
print('body:', response.text)

if not response.ok:
    print("Erro ao enviar recurso")
    print(response.status_code)
    print(response.text)
