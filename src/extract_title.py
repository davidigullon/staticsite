from markdown_to_html_node import markdown_to_html_node

def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    
    raise Exception("No h1 heading")    
    
            
