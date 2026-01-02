import requests

def callYuanqiAI(question, token, assistant):
    url = "https://yuanqi.tencent.com/openapi/v1/agent/chat/completions"
    
    headers = {
        'X-Source': 'openapi',
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {token}'
    }
    
    data = {
        "assistant_id": assistant,
        "user_id": assistant,
        "stream": False,
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text", 
                        "text": question
                    }
                ]
            }
        ]
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
            
        result = response.json()
        message = result['choices'][0].get('message', {})
        return message.get('content', 'null')
    except Exception:
        return "NoAnswer"
