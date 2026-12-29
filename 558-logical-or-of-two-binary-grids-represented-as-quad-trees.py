"""
LeetCode 558: Logical OR of Two Binary Grids Represented as Quad-Trees

Use the OR operation's shortcuts: a True leaf makes the entire region True,
while a False leaf contributes no change and the other node can be reused.
When both nodes are internal, recursively combine their four corresponding
quadrants. If all four resulting children are identical leaves, merge them
into one leaf.

Time: O(m), where m is the number of nodes visited across the two quad-trees
Auxiliary space: O(h), for the recursion stack, where h is the tree height
"""


# LeetCode provides the Node definition.
class Solution:
    def intersect(self, quadTree1, quadTree2):
        # True OR anything is True.
        if quadTree1.isLeaf and quadTree1.val:
            return quadTree1

        if quadTree2.isLeaf and quadTree2.val:
            return quadTree2

        # False OR another region is the other region.
        if quadTree1.isLeaf:
            return quadTree2

        if quadTree2.isLeaf:
            return quadTree1

        # Combine corresponding quadrants.
        top_left = self.intersect(quadTree1.topLeft, quadTree2.topLeft)
        top_right = self.intersect(quadTree1.topRight, quadTree2.topRight)
        bottom_left = self.intersect(quadTree1.bottomLeft, quadTree2.bottomLeft)
        bottom_right = self.intersect(quadTree1.bottomRight, quadTree2.bottomRight)

        children = [top_left, top_right, bottom_left, bottom_right]

        # Compress four identical leaf nodes into one leaf.
        if all(child.isLeaf for child in children):
            first_value = children[0].val
            if all(child.val == first_value for child in children):
                return Node(first_value, True, None, None, None, None)

        return Node(
            True,
            False,
            top_left,
            top_right,
            bottom_left,
            bottom_right
        )


if __name__ == "__main__":
    class Node:
        def __init__(
            self, val, isLeaf,
            topLeft=None, topRight=None,
            bottomLeft=None, bottomRight=None
        ):
            self.val = val
            self.isLeaf = isLeaf
            self.topLeft = topLeft
            self.topRight = topRight
            self.bottomLeft = bottomLeft
            self.bottomRight = bottomRight

    solution = Solution()

    # Two zero leaves remain a single zero leaf.
    zero1 = Node(False, True)
    zero2 = Node(False, True)
    result = solution.intersect(zero1, zero2)
    assert result.isLeaf is True
    assert result.val is False

    # True OR False produces a True leaf.
    result = solution.intersect(Node(True, True), Node(False, True))
    assert result.isLeaf is True
    assert result.val is True

    # Two valid internal trees combine into four True leaves,
    # which are compressed into one True leaf.
    tree1 = Node(
        False, False,
        Node(True, True), Node(True, True),
        Node(False, True), Node(False, True)
    )
    tree2 = Node(
        False, False,
        Node(False, True), Node(False, True),
        Node(True, True), Node(True, True)
    )
    result = solution.intersect(tree1, tree2)
    assert result.isLeaf is True
    assert result.val is True

    print("All sample tests passed.")
