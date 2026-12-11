class Solution:
    def mergeKLists(self, lists):

        if not lists:
            return None

        def mergeTwoLists(l1, l2):

            dummy = ListNode(0)
            current = dummy

            while l1 and l2:

                if l1.val <= l2.val:
                    current.next = l1
                    l1 = l1.next
                else:
                    current.next = l2
                    l2 = l2.next

                current = current.next

            if l1:
                current.next = l1

            if l2:
                current.next = l2

            return dummy.next

        result = lists[0]

        for i in range(1, len(lists)):
            result = mergeTwoLists(result, lists[i])

        return result