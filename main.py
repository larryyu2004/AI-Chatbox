import ollama

client = ollama.Client(host="http://127.0.0.1:11434")


# print(client.show('deepseek-r1:7b'))

# print(client.ps())

while True:
    prompt = input("Please Enter Message: ")

    response = client.chat(model="deepseek-r1:7b", messages=[
        {"role": "user", "content": prompt}
    ])

    print(response["message"]["content"])