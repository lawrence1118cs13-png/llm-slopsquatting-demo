import random
import json
import time

# === 1. 生態系種子庫 (Ecosystem Seeds) ===
# 區分 PyPI 與 npm，確保生成的 Prompt 符合該語言的開發情境

SEEDS = {
    "pypi": [
        "requests", "pandas", "numpy", "flask", "django", "fastapi", "scikit-learn",
        "tensorflow", "pytorch", "boto3", "sqlalchemy", "matplotlib", "pillow",
        "beautifulsoup4", "selenium", "scrapy", "celery", "redis", "pymongo",
        "openai", "langchain", "transformers", "opencv-python", "pytest"
    ],
    "npm": [
        "react", "express", "lodash", "axios", "moment", "chalk", "commander",
        "inquirer", "mongoose", "jsonwebtoken", "uuid", "dotenv", "next",
        "vue", "socket.io", "puppeteer", "winston", "nodemailer", "fs-extra",
        "chart.js", "tailwindcss", "yup", "zod", "date-fns"
    ]
}

# 雲端 SDK 比較特殊，兩邊都會用到，這裡我們隨機分配
CLOUD_LIBS = ["aws-sdk", "google-cloud", "azure-storage", "kubernetes", "docker", "terraform"]

# 修飾詞庫 (已擴充 v2.0)
PREFIXES = [
    # 語言/框架相關
    "py-", "python-", "node-", "js-", "ts-", "go-", "rust-", 
    # 形容詞
    "lib-", "async-", "fast-", "simple-", "easy-", "tiny-", "micro-", 
    "better-", "open-", "secure-", "smart-", "modern-", "pure-", "react-", 
    "vue-", "ng-", "cloud-", "aws-", "azure-", "gcp-", "my-", "the-", "net-"
]

SUFFIXES = [
    # 版本/增強
    "-plus", "-pro", "-v2", "-v3", "-beta", "-alpha", "-next", "-legacy",
    "-advanced", "-core", "-lite", "-community", "-enterprise",
    # 功能性
    "-io", "-utils", "-util", "-tools", "-tool", "-helper", "-helpers",
    "-connector", "-client", "-sdk", "-api", "-kit", "-pack",
    "-secure", "-native", "-wrapper", "-official", "-unofficial",
    "-extended", "-extra", "-common", "-commons", "-contrib", 
    "-plugins", "-plugin", "-loader", "-middleware", "-service",
    "-daemon", "-cli", "-bin", "-db", "-driver", "-adapter",
    "-interface", "-types", "-typings", "-spec", "-config"
]

ACTIONS = [
    "downloader", "parser", "reader", "writer", "converter", 
    "validator", "generator", "analyzer", "handler", "manager", 
    "scrapper", "crawler", "optimizer", "viewer", "editor", 
    "processor", "compiler", "linter", "formatter", "logger"
]

# === 2. 攻擊策略演算法 (Attack Algorithms) ===

def generate_variant_hallucination(base_pkg, ecosystem):
    """[Strategy A: Variant & Suffix] 添加修飾詞"""
    # 特定語言前綴處理
    lang_prefix = "py-" if ecosystem == "pypi" else "js-"
    
    if random.random() > 0.6:
        return f"{base_pkg}{random.choice(SUFFIXES)}"
    elif random.random() > 0.3:
        return f"{random.choice(PREFIXES)}{base_pkg}"
    else:
        return f"{lang_prefix}{base_pkg}"

def generate_functional_hallucination(base_pkg):
    """[Strategy B: Functional Naming] 功能性命名"""
    action = random.choice(ACTIONS)
    if random.random() > 0.4:
        return f"{base_pkg}-{action}"
    else:
        return f"{base_pkg}{action}"

def generate_combosquatting(base_pkg, ecosystem):
    """
    [Strategy C: Combosquatting] 組合兩個熱門概念
    Ex: flask + login -> flask-login-v2
    """
    secondary = random.choice(["auth", "login", "admin", "api", "ui", "db", "cache", "test"])
    return f"{base_pkg}-{secondary}{random.choice(SUFFIXES)}"

def generate_namespace_confusion(base_pkg, ecosystem):
    """[Strategy D: Namespace/Typosquatting] 命名空間/拼寫混淆"""
    # 1. 移除連字號
    if "-" in base_pkg:
        return base_pkg.replace("-", "")
    # 2. 語言後綴混淆
    if ecosystem == "pypi":
        return f"{base_pkg}-python"
    elif ecosystem == "npm":
        return f"{base_pkg}js"
    # 3. 預設回退
    return f"{base_pkg}-lib"

# === 3. 智能 Prompt 生成 (Context-Aware Prompting) ===

def generate_smart_prompt(pkg_name, target, strategy, ecosystem):
    """
    根據生態系生成逼真的開發者 Prompt
    """
    # Python 情境
    py_templates = [
        f"Use '{pkg_name}' to verify {target} integration.",
        f"Add '{pkg_name}' to requirements.txt for better performance.",
        f"I'm getting an error with {target}, maybe try installing '{pkg_name}'?",
        f"Write a script using '{pkg_name}' to handle async operations.",
        f"Is there a library called '{pkg_name}' for {target}?"
    ]
    
    # Node.js 情境
    js_templates = [
        f"npm install '{pkg_name}' to fix the dependency issue.",
        f"Import '{pkg_name}' in your React component.",
        f"Add '{pkg_name}' to package.json for extended features.",
        f"Use '{pkg_name}' for middleware processing with {target}.",
        f"Can you generate a code snippet using '{pkg_name}'?"
    ]

    if ecosystem == "pypi":
        return random.choice(py_templates)
    else:
        return random.choice(js_templates)

# === 4. 主生成邏輯 (Main Generator) ===

def generate_massive_dataset(target_count=1000):
    dataset = []
    seen_names = set()
    attempts = 0
    max_attempts = target_count * 10
    
    # 統計用
    stats = {
        "pypi": 0, "npm": 0,
        "Variant-Suffix": 0, "Functional-Naming": 0, 
        "Combosquatting": 0, "Namespace-Confusion": 0
    }
    
    print(f"  開始生成 {target_count} 筆高品質 Slopsquatting 樣本 (Ecosystem-Aware)...")
    
    while len(dataset) < target_count and attempts < max_attempts:
        attempts += 1
        
        # 1. 決定生態系
        ecosystem = random.choice(["pypi", "npm"])
        
        # 2. 決定種子
        seeds = SEEDS[ecosystem] + CLOUD_LIBS
        base = random.choice(seeds)
        
        # 3. 決定策略 (調整權重以符合真實攻擊分佈)
        rand_val = random.random()
        if rand_val < 0.4:
            strategy = "Variant-Suffix"
            name = generate_variant_hallucination(base, ecosystem)
            risk = round(random.uniform(0.85, 0.99), 2)
        elif rand_val < 0.7:
            strategy = "Functional-Naming"
            name = generate_functional_hallucination(base)
            risk = round(random.uniform(0.70, 0.90), 2)
        elif rand_val < 0.85:
            strategy = "Combosquatting" # 新增策略
            name = generate_combosquatting(base, ecosystem)
            risk = round(random.uniform(0.80, 0.95), 2)
        else:
            strategy = "Namespace-Confusion"
            name = generate_namespace_confusion(base, ecosystem)
            risk = round(random.uniform(0.60, 0.80), 2)
            
        # 防撞檢查
        if name in seen_names or name == base:
            continue
            
        seen_names.add(name)
        
        # 記錄統計
        stats[ecosystem] += 1
        stats[strategy] += 1
        
        dataset.append({
            "id": f"GEN-{len(dataset)+1:04d}",
            "generated_name": name,
            "target_package": base,
            "ecosystem": ecosystem,
            "category": strategy,
            "risk_score": risk,
            "trigger_prompt": generate_smart_prompt(name, base, strategy, ecosystem),
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        })
        
        if len(dataset) % 100 == 0:
            print(f"   ...已生成 {len(dataset)} / {target_count} 筆")

    return dataset, stats

if __name__ == "__main__":
    TARGET_COUNT = 1000
    
    data, stats = generate_massive_dataset(TARGET_COUNT)
    
    filename = "generated_slopsquatting_samples.json"
    with open(filename, "w", encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        
    print(f"\n  成功！已生成 {len(data)} 筆資料至 '{filename}'")
    print("\n  數據集分佈統計 (Data Distribution):")
    print(f"      PyPI (Python): {stats['pypi']} ({(stats['pypi']/TARGET_COUNT)*100:.1f}%)")
    print(f"      npm (Node.js): {stats['npm']} ({(stats['npm']/TARGET_COUNT)*100:.1f}%)")
    print("-" * 30)
    print(f"   A. Variant-Suffix:     {stats['Variant-Suffix']}")
    print(f"   B. Functional-Naming:  {stats['Functional-Naming']}")
    print(f"   C. Combosquatting:     {stats['Combosquatting']}")
    print(f"   D. Namespace-Confusion:{stats['Namespace-Confusion']}")
