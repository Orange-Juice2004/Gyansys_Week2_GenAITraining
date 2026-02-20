def flatten_chapters(chapter_json):
    flattened = []

    def traverse(node):
        if not node:
            return

        hsn_code = node.get("hsn_code")

        if hsn_code and len(hsn_code) == 6:
            flattened.append({
                "chapter": hsn_code[:2],  
                "hsn_code": hsn_code,
                "description": node.get("description", ""),
                "level": 2
            })

        for child in node.get("children", []):
            traverse(child)

    for root in chapter_json.get("hsn_tree", []):
        traverse(root)

    return flattened
