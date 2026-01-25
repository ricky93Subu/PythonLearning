import requests as re

#Hit Google.com URL
url = "https://www.google.com"
url_response = re.get(url)

#Store respone payload in an arrau
payload = [url_response.status_code, url_response.headers, url_response.text]

if url_response.status_code == 200:
    print("Google.com is reachable.")
else:
    print("Google.com is not reachable.")

#Printing the Payload
print("Response Status Code:", payload[::-1])