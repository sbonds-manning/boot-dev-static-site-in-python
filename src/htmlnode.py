class HTMLNode:
    def __init__(self, tag = None, value = None, children = None, props = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("to_html not implemented yet")
    
    def props_to_html(self):
        html_props = ""
        if self.props is None:
            return ""
        
        for prop in self.props:
            html_props += f" {prop}=\"{self.props[prop]}\""
        # Keep the leading space for later concatenation
        return html_props
    
    def __repr__(self):
        return f"HTMLNode(tag:{self.tag}, value:{self.value}, children:{self.children}, props:{self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props = None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if not self.value:
            raise ValueError("A leaf node must have a value")
        if not self.tag:
            return self.value
        
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode(tag:{self.tag}, value:{self.value}, props:{self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props = None):
        super().__init__(tag, None, children , props)

    def to_html(self):
        if not self.children:
            raise ValueError("A parent node must have a child node (and a tag)")
        if not self.tag:
            raise ValueError("A parent node must have a tag")
        
        # When we get to leaf nodes, the actual HTML values get added
        # until then, it's just tags.
        html_result = f"<{self.tag}>"
        for child in self.children:
            html_result += child.to_html()
        html_result += f"</{self.tag}>"

        return html_result