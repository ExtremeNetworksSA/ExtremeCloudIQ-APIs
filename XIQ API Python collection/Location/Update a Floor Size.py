import requests
         
floorId = f'{floor_id}'
baseUrl = 'https://api.extremecloudiq.com'
access_token = '***'

url = f"{baseUrl}/locations/floor/{floorId}/resize"
headers = {'Authorization': f'Bearer {access_token}'}
params = {}
body = {
  "metric_height": 0.1,
  "metric_width": 0.1,
  "length_unit": "string"
}


response = requests.put(url, headers=headers, params=params)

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
