import subprocess

def check_device(ip_adress):
    result = subprocess.run(
        ["ping", "-c", "4", ip_adress],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        return "Online"
    else:
        return "No Response"

status = check_device("10.200.2.15")
print ("Device status:", status)