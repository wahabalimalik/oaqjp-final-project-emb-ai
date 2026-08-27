import requests


def emotion_detector(text_to_analyze):
    url = "https://sn-watson-emotion.labs.skills.network/watson.pth"

    response = requests.post(
        url,
        json={"raw_document": {"text": text_to_analyze}}
    )

    return response.json()


def application():
    text_to_analyze = input("Enter text to analyze: ")
    result = emotion_detector(text_to_analyze)

    print(result)


if __name__ == "__main__":
    application()