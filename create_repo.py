import urllib.request, json
import os

# GitHub token should be provided via environment variable or token file
# GITHUB_TOKEN = os.getenv('GITHUB_TOKEN')

def create_repo(token, name):
    url = 'https://api.github.com/user/repos'
    data = json.dumps({'name': name, 'private': False}).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={
        'Authorization': f'Bearer {token}',
        'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28',
        'Content-Type': 'application/json'
    })

    try:
        with urllib.request.urlopen(req) as f:
            res = json.loads(f.read().decode('utf-8'))
            print("Success:", res.get("html_url"))
    except Exception as e:
        print("Error:", e)
