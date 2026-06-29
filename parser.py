log_file = "logs/auth.log"

with open(log_file, "r") as file:
    logs = file.readlines()

for log in logs:

    words = log.split()

    if "Failed" in words:
        status = "Failed"
    elif "Accepted" in words:
        status = "Accepted"
    else:
        status = "Unknown"

    user = words[7]
    ip = words[9]

    print("Status :", status)
    print("User   :", user)
    print("IP     :", ip)
    print("-------------------")