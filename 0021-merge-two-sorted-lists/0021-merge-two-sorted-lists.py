class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        result=ListNode(0)
        head=result

        while list1 and list2 :
            if list1.val <= list2.val:
                head.next=list1
                list1=list1.next
            else:
                head.next=list2
                list2=list2.next
            head=head.next   
        if list1:
            head.next=list1
        if list2:
            head.next=list2
        return result.next              

        