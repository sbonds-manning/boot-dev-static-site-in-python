import unittest

from htmlnode import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):
    def test_to_html_not_implemented(self):
        node = HTMLNode()
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_props_to_html_none(self):
        node = HTMLNode()
        self.assertIsNone(node.props_to_html())

    def test_props_to_html_href_01(self):
        node = HTMLNode(props={"href": "https://stevebonds.com"})
        self.assertEqual(node.props_to_html(), ' href="https://stevebonds.com"')

    def test_repr_01(self):
        node = HTMLNode(props={"href": "https://stevebonds.com"})
        self.assertEqual(f"{node}", 'HTMLNode(tag:None, value:None, children:None, props:{\'href\': \'https://stevebonds.com\'})')

class TestLeafNode(unittest.TestCase):
    def test_leaf_without_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_repr_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(f"{node}", 'LeafNode(tag:p, value:Hello, world!, props:None)')