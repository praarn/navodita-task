from transformers import pipeline


classifier = None


def load_model():

    global classifier

    if classifier is None:

        classifier = pipeline(
            "sentiment-analysis",
            model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
            revision="714eb0f"
        )


def analyze_social_pulse(texts):

    load_model()

    panic_keywords = [

        "earthquake",
        "flood",
        "fire",
        "explosion",
        "help",
        "panic",
        "shaking",
        "evacuate",
        "storm",
        "collapse"
    ]

    alerts = []

    for text in texts:

        result = classifier(text)[0]

        score = result["score"]

        label = result["label"]

        panic_detected = any(
            keyword in text.lower()
            for keyword in panic_keywords
        )

        alerts.append({

            "text": text,

            "sentiment": label,

            "confidence": round(score * 100, 2),

            "panic_detected": panic_detected
        })

    return alerts