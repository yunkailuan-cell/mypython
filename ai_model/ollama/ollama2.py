import ollama
#client = ollama.Client(host="http://192.168.88.100:11434")
response = ollama.chat(model='qwen3.5:0.8b',messages=[{"role":"user","content":"你是谁?"}])
print(response.message.content)
print(ollama.list())
print(ollama.ps())
while True:
    prompt = input("请输入您的问题：")
    response = ollama.chat(model='qwen3.5:0.8b',
                           messages=[{'role': 'user', 'content': prompt}, ])
    result = response['message']['content']
    print(result)