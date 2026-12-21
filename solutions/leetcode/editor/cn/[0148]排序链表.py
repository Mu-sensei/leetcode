class Solution(object):
    def sortList(self, head):
        if not head or not head.next:
            return head
        n = 0
        cur = head
        while cur:
            n += 1
            cur = cur.next
        dummy = ListNode(0)
        dummy.next = head
        step = 1
        while step < n:
            prev, cur = dummy, dummy.next
            while cur:
                left = cur
                right = self._split(left, step)
                cur = self._split(right, step)
                merged, tail = self._merge(left, right)
                prev.next = merged
                prev = tail
            step <<= 1
        return dummy.next

    def _split(self, head, step):
        for _ in range(step - 1):
            if not head:
                break
            head = head.next
        if not head:
            return None
        nxt = head.next
        head.next = None
        return nxt

    def _merge(self, a, b):
        dummy = ListNode(0)
        cur = dummy
        while a and b:
            if a.val <= b.val:
                cur.next, a = a, a.next
            else:
                cur.next, b = b, b.next
            cur = cur.next
        cur.next = a or b
        while cur.next:
            cur = cur.next
        return dummy.next, cur
