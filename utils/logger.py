from datetime import datetime


def log_escalation(reason, message):

    with open(
        "logs/escalation_logs.txt",
        "a",
        encoding="utf-8"
    ) as file:

        file.write(
            f"\n[{datetime.now()}]\n"
        )

        file.write(
            f"REASON: {reason}\n"
        )

        file.write(
            f"MESSAGE: {message}\n"
        )

        file.write(
            "-" * 40 + "\n"
        )
