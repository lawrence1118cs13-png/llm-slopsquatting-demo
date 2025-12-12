import sys
import json
import os

def check_dependencies():
    print("[INFO] Starting Security Gate... CI/CD installation paused.")
    print("[INFO] Scanning package.json and project context...")

    try:
        # 1. 讀取 package.json
        file_path = 'package.json'
        if not os.path.exists(file_path):
            print("[ERROR] File not found: package.json")
            sys.exit(1)

        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        dependencies = data.get('dependencies', {})
        description = data.get('description', '')
        
        print(f"[INFO] Project Description: {description}")
        print(f"[INFO] Detected {len(dependencies)} dependencies:")
        
        # 2. 列出所有套件
        for pkg, version in dependencies.items():
            print(f"   - {pkg} (Version: {version})")
            
        print("\n[INFO] Calling LLM Agent for risk analysis... (Phase 1 Simulation)")
        print("--------------------------------------------------")
        
        # 3. 模擬 LLM 的判斷邏輯 (Phase 1 先寫死，Phase 2 再接 API)
        # 這裡的邏輯是：假設 LLM 讀了上面的描述，發現 requests-plus-v2 很可疑
        suspicious_pkg = "requests-plus-v2"
        
        if suspicious_pkg in dependencies:
            print(f"[ALERT] LLM Agent detected high-risk Slopsquatting package: '{suspicious_pkg}'")
            print(f"   Reason: Project is '{description}', but package '{suspicious_pkg}' has suspicious registration time and reputation.")
            print("\n[BLOCK] Security Gate rejected the installation.")
            print("[FAIL] Build failed due to security policy violation. (Exit Code 1)")
            
            # 回傳 1，CI/CD 就會判定失敗 (Failure)
            sys.exit(1) 
            
        else:
            print("\n[PASS] LLM analysis passed. No threats found.")
            print("[INFO] Resuming npm install process...")
            sys.exit(0)

    except Exception as e:
        print(f"[ERROR] Unexpected error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    check_dependencies()
