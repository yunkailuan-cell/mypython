import ollama
client = ollama.Client(host="http://192.168.88.100:11434")
#[{'role': 'user', 'content': prompt}, ]
def get_response(prompt:str):
    response = client.chat(model='qwen2:0.5b',messages=prompt)
    result = response['message']['content']
    return result

