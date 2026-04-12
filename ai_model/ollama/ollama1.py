import requests
class ollama:
    def __init__(self,url, model, role):
        self.url = url
        self.model = model
        self.role = role
    def send(self,message):
        json = {
            "model": self.model,
            "messages":[
                {
                    "role": self.role,
                    "content": message
                }
            ],
            "stream": False
        }
        response = requests.post(self.url, json=json)
        return response.json().get("message").get("content")
url="http://192.168.88.100:11434/api/chat"
model="qwen2:0.5b";role="user"
o=ollama(url, model, role)
while True:
    print(o.send(input("input message:")))
