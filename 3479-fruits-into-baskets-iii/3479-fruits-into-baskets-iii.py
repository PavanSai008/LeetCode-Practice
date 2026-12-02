from typing import List

class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        # c=0
        # for f in fruits:
        #     for i,b in enumerate(baskets):
        #         if b==0 and i<len(baskets)-2:
        #             continue
        #         if f<=b:
        #             baskets[i]=0
        #             break
        #         elif i==len(baskets)-1:
        #             c+=1
        # return c

        n = len(baskets)
        tree = [0] * (4 * n)

        # Build the max segment tree
        def build(node: int, start: int, end: int) -> None:
            if start == end:
                tree[node] = baskets[start]
                return
            mid = (start + end) // 2
            build(2 * node, start, mid)
            build(2 * node + 1, mid + 1, end)
            tree[node] = max(tree[2 * node], tree[2 * node + 1])

        # Find leftmost index with capacity >= val, set it to -1, and return True if found
        def query_and_update(node: int, start: int, end: int, val: int) -> bool:
            if tree[node] < val:
                return False
            if start == end:
                tree[node] = -1  # Mark basket as used
                return True
            
            mid = (start + end) // 2
            # Prioritize the left subtree to guarantee the leftmost available basket
            if tree[2 * node] >= val:
                found = query_and_update(2 * node, start, mid, val)
            else:
                found = query_and_update(2 * node + 1, mid + 1, end, val)
            
            # Update parent max capacity after consuming the leaf basket
            tree[node] = max(tree[2 * node], tree[2 * node + 1])
            return found

        build(1, 0, n - 1)
        
        unplaced = 0
        for fruit in fruits:
            if not query_and_update(1, 0, n - 1, fruit):
                unplaced += 1
                
        return unplaced