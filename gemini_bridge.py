import subprocess
import sys

def call_gemini(prompt):
    try:
        # 调用 gemini CLI，使用非交互模式
        process = subprocess.Popen(
            ['gemini', '--non-interactive', prompt],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding='utf-8'
        )
        stdout, stderr = process.communicate()
        
        if process.returncode == 0:
            return stdout.strip()
        else:
            return f"Error: {stderr.strip()}"
    except Exception as e:
        return f"System Error: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        user_input = " ".join(sys.argv[1:])
        print(call_gemini(user_input))
    else:
        print("Usage: python gemini_bridge.py <your_prompt>")
