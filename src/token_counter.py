"""Count tokens using tiktoken when available."""
def count_tokens(text: str, model: str = "gpt-4o-mini") -> int:
    try:
        import tiktoken
        try:
            encoding = tiktoken.encoding_for_model(model)
        except KeyError:
            encoding = tiktoken.get_encoding("cl100k_base")
        return len(encoding.encode(text))
    except Exception:
        # Token count is an estimate only if tokenizer loading fails.
        return len(text.split())
