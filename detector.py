log_file = "logs/auth.log"

failed_ips = {}

with open(log_file, "r") as file:
    logs = file.readlines()

for log in logs:

    if "Failed" in log:

        words = log.split()

        ip = words[9]

        if ip in failed_ips:
            failed_ips[ip] += 1
        else:
            failed_ips[ip] = 1

print("Security Alerts")
print("----------------")

for ip, count in failed_ips.items():

    if count >= 3:
        print("🚨 HIGH ALERT")
        print("IP Address :", ip)
        print("Failed Logins :", count)
        print("Possible Brute Force Attack")
        print("----------------------------")

    else:
        print("✅ Normal")
        print("IP Address :", ip)
        print("Failed Logins :", count)
        print("----------------------------")