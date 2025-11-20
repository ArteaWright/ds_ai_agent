from weather_agent import invoke_agent


def main():
    reply = invoke_agent("What's the weather in Charlotte, NC?")
    print(reply)


if __name__ == "__main__":
    main()
