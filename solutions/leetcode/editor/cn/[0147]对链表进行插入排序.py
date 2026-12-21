class Solution(object):
    def insertionSortList(self, head):
        dummy = ListNode(0)
        cur = head
        while cur:
            nxt = cur.next
            pre = dummy
            while pre.next and pre.next.val < cur.val:
                pre = pre.next
            cur.next = pre.next
            pre.next = cur
            cur = nxt
        return dummy.next
