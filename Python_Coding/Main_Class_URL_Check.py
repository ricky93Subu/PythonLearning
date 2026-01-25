import requests
import subprocess
import platform

def url_acceptor_check(url):
    try:
        url_response = requests.get(url)
        response_payload = [url_response.status_code, url_response.headers, url_response.text]
        success = url_response.status_code == 200
        return success, response_payload
    except requests.RequestException as e:
        print(f"Error reaching {url}: {e}")
        return False, None

def ping_host(host):
    # Choose correct ping parameter based on OS
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "4", host]  # 4 packets
    try:
        output = subprocess.check_output(command, universal_newlines=True)
        return True, output
    except subprocess.CalledProcessError as e:
        return False, e.output

if __name__ == "__main__":
    user_url = input("Enter a URL to hit for Checking: ")
    ww_url = input("Enter a www.xxx.com to ping for Checking: ")

    success, payload = url_acceptor_check(user_url)
    if success:
        print(f"{user_url} is reachable.")
    else:
        print(f"{user_url} is not reachable.")
    print("Response Payload:", payload if payload else "No payload available.")

    ping_success, ping_response = ping_host(ww_url)
    if ping_success:
        print(f"Ping to {ww_url} successful.")
    else:
        print(f"Ping to {ww_url} failed.")
    print("Ping Response:\n", ping_response)
