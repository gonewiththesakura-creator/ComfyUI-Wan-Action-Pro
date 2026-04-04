from flask import Flask, request, jsonify
import subprocess
import json
import datetime

LOG_FILE = r"C:\Users\admin\gemini_proxy.log"

def log(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")

app = Flask(__name__)

@app.route('/v1/chat/completions', methods=['POST'])
def chat_completions():
    log("Received a request from OpenClaw")
    data = request.json
    messages = data.get('messages', [])
    
    user_prompt = ""
    for msg in reversed(messages):
        if msg['role'] == 'user':
            user_prompt = msg['content']
            break
    
    log(f"Prompt: {user_prompt[:100]}")
    
    try:
        log("Calling Gemini CLI...")
        # 增加超时处理，防止挂死
        result = subprocess.run(
            ['gemini', '-p', user_prompt, '-o', 'text'],
            capture_output=True, text=True, encoding='utf-8', timeout=60
        )
        
        if result.returncode == 0:
            response_text = result.stdout.strip()
            log("Gemini responded successfully")
        else:
            response_text = f"CLI Error: {result.stderr.strip()}"
            log(f"Gemini CLI Error: {result.stderr}")
            
    except subprocess.TimeoutExpired:
        response_text = "Error: Gemini CLI process timed out (took too long)."
        log("Error: Timeout")
    except Exception as e:
        response_text = f"Internal Proxy Error: {str(e)}"
        log(f"Internal Error: {str(e)}")

    return jsonify({
        "id": "chatcmpl-gemini-local",
        "object": "chat.completion",
        "created": int(datetime.datetime.now().timestamp()),
        "model": "gemini-local",
        "choices": [{
            "index": 0,
            "message": {
                "role": "assistant",
                "content": response_text
            },
            "finish_reason": "stop"
        }]
    })

if __name__ == '__main__':
    log("Proxy Server Starting...")
    app.run(port=8000)
