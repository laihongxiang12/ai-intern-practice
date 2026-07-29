from app.config import DEFAULT_CHUNK_OVERLAP, DEFAULT_CHUNK_SIZE


def split_text(
    text: str,
    *,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    overlap: int = DEFAULT_CHUNK_OVERLAP,
) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size 必须是正整数")
    if overlap < 0:
        raise ValueError("overlap 不能是负数")
    if overlap >= chunk_size:
        raise ValueError("overlap 必须小于 chunk_size")

    normalized = "\n".join(line.strip() for line in text.splitlines() if line.strip())
    if not normalized:
        return []

    chunks: list[str] = []
    start = 0

    while start < len(normalized):
        end = min(start + chunk_size, len(normalized))
        chunks.append(normalized[start:end])
        if end == len(normalized):
            break
        start = end - overlap

    return chunks

