def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    cleaned_blocks = []
    for block in blocks:
        cleaned = block.strip()
        if cleaned != "":
            cleaned_blocks.append(cleaned)
    return cleaned_blocks
        
        
        
        