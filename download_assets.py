import os
import sys
import urllib.request

MODELS = {
    "model1.glb": "https://oss.coinmail.org/prompt/6cf0ad50-c3f4-4998-8918-03a058a56fa5.glb",
    "model2.glb": "https://oss.coinmail.org/prompt/c50b246a-a9af-4f12-b154-e7079d3e5385.glb",
    "model3.glb": "https://oss.coinmail.org/prompt/644bcf9e-1f3f-4af8-97bd-abe576cc7d58.glb"
}

def main():
    print("Project: AI-Core — 3D Asset Downloader")
    print("=======================================")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    for filename, url in MODELS.items():
        print(f"\n[TARGET] Downloading {filename}...")
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req) as response:
                total_size = int(response.info().get('Content-Length', 0))
                read_so_far = 0
                block_size = 1024 * 1024 # 1MB blocks
                
                with open(filename, 'wb') as out_file:
                    while True:
                        buffer = response.read(block_size)
                        if not buffer:
                            break
                        read_so_far += len(buffer)
                        out_file.write(buffer)
                        
                        if total_size > 0:
                            percent = min(100, (read_so_far * 100) // total_size)
                            sys.stdout.write(f"\rDownloading... {percent}% ({read_so_far // (1024*1024)}MB / {total_size // (1024*1024)}MB)")
                        else:
                            sys.stdout.write(f"\rDownloading... {read_so_far // (1024*1024)}MB")
                        sys.stdout.flush()
                        
            print(f"\n[SUCCESS] Saved as {os.path.abspath(filename)}")
        except Exception as e:
            print(f"\n[ERROR] Failed to download {filename}: {e}")
            
    print("\nAll downloads completed! You can now launch run_dashboard.py to play.")

if __name__ == "__main__":
    main()
