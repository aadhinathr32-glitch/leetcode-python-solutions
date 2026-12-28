class Solution:
    def rotateRight(self, head, k):
        if not head or not head.next or k == 0:
            return head

        # Find the length and the last node.
        length = 1
        tail = head

        while tail.next:
            tail = tail.next
            length += 1

        # Remove full rotations.
        k %= length

        if k == 0:
            return head

        # Make the list circular.
        tail.next = head

        # Find the new tail: (length - k - 1) steps from head.
        steps = length - k - 1
        new_tail = head

        for _ in range(steps):
            new_tail = new_tail.next

        # Break the circle to get the rotated list.
        new_head = new_tail.next
        new_tail.next = None

        return new_head
