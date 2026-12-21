class Solution(object):
    def reorderList(self, head):
        if not head:
            return
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        cur = slow.next
        slow.next = None
        prev = None
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        a, b = head, prev
        while b:
            na, nb = a.next, b.next
            a.next = b
            b.next = na
            a, b = na, nb
