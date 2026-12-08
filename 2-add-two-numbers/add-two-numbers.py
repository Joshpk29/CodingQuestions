# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        item_placer = 1
        item_1 = 0
        item_2 = 0
        is_next_val_1, is_next_val_2 = True, True

        while is_next_val_1:
            item_1 += (l1.val*item_placer)
            if l1.next != None:
                l1 = l1.next
                item_placer = item_placer * 10
            else:
                is_next_val_1 = False
        
        item_placer = 1
        while is_next_val_2:
            item_2 += (l2.val*item_placer)
            if l2.next != None:
                l2 = l2.next
                item_placer = item_placer * 10
            else:
                is_next_val_2 = False

        total = str(item_1 + item_2)
        List_node = ListNode(val=int(total[len(total)-1]), next=None)
        First_node = List_node
        for item in range(len(total)-2, -1, -1):
            List_node.next = ListNode(val=int(total[item]), next=None)
            List_node = List_node.next
            
        return First_node
            

        
        
