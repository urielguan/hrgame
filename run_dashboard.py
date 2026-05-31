import http.server
import socketserver
import webbrowser
import threading
import os

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class CORSHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'X-Requested-With, Content-Type')
        super().end_headers()

def start_server():
    handler = CORSHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"\n[SERVER] Serving AI-Core Dashboard on http://localhost:{PORT}")
        print("[SERVER] Press Ctrl+C to stop.")
        httpd.serve_forever()

def main():
    os.chdir(DIRECTORY)
    print("Project: AI-Core — Local Sandbox Server")
    print("=======================================")
    
    # 检查 GLB 资产是否存在
    missing_assets = []
    for model_name in ["model1.glb", "model2.glb", "model3.glb"]:
        if not os.path.exists(model_name):
            missing_assets.append(model_name)
            
    if missing_assets:
        print(f"[WARN] Missing local 3D assets: {', '.join(missing_assets)}")
        print("[WARN] Please run: python3 download_assets.py to download models.")
        print("[WARN] Loading dashboard now; 3D models will display once downloaded.")
    else:
        print("[SUCCESS] All 3D asset models found locally!")

    # 启动服务器线程
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()

    # 打开浏览器
    print(f"[BROWSER] Launching browser: http://localhost:{PORT}")
    webbrowser.open(f"http://localhost:{PORT}")
    
    # 保持主线程运行
    try:
        server_thread.join()
    except KeyboardInterrupt:
        print("\n[SERVER] Stopped.")

if __name__ == "__main__":
    main()
