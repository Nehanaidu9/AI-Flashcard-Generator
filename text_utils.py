def clean_text(text):

    text = text.replace("**", "")

    text = text.replace("###", "")

    return text.strip()