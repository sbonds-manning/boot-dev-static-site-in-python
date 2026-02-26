import unittest

from textnode import TextNode, TextType, text_node_to_html_node

class TestTextNode(unittest.TestCase):
    def test_eq_01(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_02(self):
        node = TextNode("This is a text node", TextType.BOLD,"ftp://this.is.a.weird.host")
        node2 = TextNode("This is a text node", TextType.BOLD,"ftp://this.is.a.weird.host")
        self.assertEqual(node, node2)

    def test_repr_01(self):
        node = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(f"{node}","TextNode(This is a text node, TextType.BOLD, None)")

    def test_not_eq_01(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_not_eq_02(self):
        node = TextNode("This is a test node", TextType.TEXT)
        node2 = TextNode("This is a text node", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_not_eq_02(self):
        node = TextNode("nodel", TextType.TEXT,"http://url.name")
        node2 = TextNode("nodel", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

if __name__ == "__main__":
    unittest.main()
