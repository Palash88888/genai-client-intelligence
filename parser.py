def parse_conversation(uploaded_file):
    """
    Reads uploaded text file and returns conversation.
    """
    return uploaded_file.read().decode("utf-8").strip()