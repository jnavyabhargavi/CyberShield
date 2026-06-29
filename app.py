from flask import Flask, render_template, request
import plotly.express as px

app = Flask(__name__)

@app.route("/")
def home():

    log_file = "logs/auth.log"

    with open(log_file, "r") as file:
        logs = file.readlines()

    total_logs = len(logs)

    failed = 0
    success = 0
    failed_ips = {}

    for log in logs:

        if "Failed" in log:
            failed += 1

            words = log.split()
            ip = words[9]

            if ip in failed_ips:
                failed_ips[ip] += 1
            else:
                failed_ips[ip] = 1

        elif "Accepted" in log:
            success += 1

    high_risk = []

    for ip, count in failed_ips.items():
        if count >= 3:
            high_risk.append((ip, count))

    # Pie Chart
    fig = px.pie(
        names=["Failed", "Successful"],
        values=[failed, success],
        title="Login Statistics"
    )

    chart = fig.to_html(full_html=False)

    return render_template(
        "index.html",
        total=total_logs,
        failed=failed,
        success=success,
        high_risk=high_risk,
        chart=chart
    )


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["logfile"]

    if file:
        file.save("logs/auth.log")

    return home()


if __name__ == "__main__":
    app.run(debug=True)