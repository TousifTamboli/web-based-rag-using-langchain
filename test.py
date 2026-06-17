def format_docs_with_metadata(docs):

    formatted_chunks = []

    for idx, doc in enumerate(docs, start=1):

        category = doc.metadata.get(
            "policy_category",
            "Unknown Policy"
        )

        url = doc.metadata.get(
            "source_url",
            "No URL provided"
        )

        chunk_text = f"""
        [Source {idx}]

        Policy Category: {category}
        Source URL: {url}

        Content:
        {doc.page_content}
        """

        formatted_chunks.append(chunk_text)

    return "\n".join(formatted_chunks)