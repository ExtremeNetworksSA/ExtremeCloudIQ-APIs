import requests
         
folderId = f'{floor_id}'
baseUrl = 'https://api.extremecloudiq.com'
access_token = '***'

url = f"{baseUrl}/locations/folder/{folderId}/perimeters"
headers = {'Authorization': f'Bearer {access_token}'}
params = {}
body = {
  "id": 0,
  "type": "string",
  "vertexes": [
    {
      "x": 0.1,
      "y": 0.1
    }
  ]
}


response = requests.post(url, headers=headers, params=params)

print("Status Code:", response.status_code)

content_type = response.headers.get('Content-Type')
if content_type and 'application/json' in content_type:
    try:
        print("Response Body:", response.json())
    except ValueError:
        print("Response is not valid JSON")
else:
    print("Content-Type is not application/json")
    print(response.text)
