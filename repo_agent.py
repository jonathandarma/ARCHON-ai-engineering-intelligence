import os

def analyze_repository(path: str):
    files = []

    for root, dirs, filenames in os.walk(path):
        for file in filenames:
            files.append(file)

    return {
        "total_files": len(files),
        "sample_files": files[:10]
    }
