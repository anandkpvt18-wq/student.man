import urllib.request, json

def test_connection(token):
    url = 'https://api.github.com/user'
    req = urllib.request.Request(url, headers={
        'Authorization': f'Bearer {token}',
        'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28',
    })

    try:
        with urllib.request.urlopen(req) as f:
            print("Success!")
    except Exception as e:
        print("Error:", e)
