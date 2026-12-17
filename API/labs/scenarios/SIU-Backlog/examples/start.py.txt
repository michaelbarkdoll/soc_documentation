from desk import inbox

RULE = "If several services appear, use the first one mentioned."


def question(ticket):
    message = ticket["contact"] + " " + ticket["message"]
    return (
        "Classify this fictional help-desk request. "
        "Use Printing for printer issues, Network for Wi-Fi or VPN, "
        "or Unclear if the service is unknown. "
        + RULE + " Return only the topic name.\n"
        + message
    )


if __name__ == "__main__":
    tickets = inbox()
    print(question(tickets[0]))
