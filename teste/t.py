import requests

TOKEN = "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"



HEADERS = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {TOKEN}",
    "X-GitHub-Api-Version": "2022-11-28"
}



def criar_gist(content):
    url = "https://api.github.com/gists"
    payload = {
        "description": "ip",
        "public": False,
        "files": {
            "ip.txt": {
                "content": content
            }
        }
    }

    r = requests.post(url, headers=HEADERS, json=payload)

    if r.status_code == 201:
        data = r.json()
        print("criado:", data["id"])
        print("url:", data["html_url"])
        return data["id"]
    else:
        print("erro:", r.status_code)
        print(r.text)
        return None


if __name__ == "__main__":
    criar_gist("192.168.1.1/10")
