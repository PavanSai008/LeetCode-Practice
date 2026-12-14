# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if not lists:
            return 
        def merge(l1,l2):
            d=ListNode(0)
            t=d
            while l1 and l2:
                if l1.val<=l2.val:
                    t.next=l1
                    l1=l1.next
                else:
                    t.next=l2
                    l2=l2.next
                t=t.next
            t.next=l1 or l2
            return d.next
        result=lists[0]
        for i in range(1,len(lists)):
            result=merge(result,lists[i])
        return result