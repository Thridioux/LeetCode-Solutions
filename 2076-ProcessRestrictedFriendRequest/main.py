class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        rank = [0] * n
        
        def find(i: int) -> int:
            path = []
            while parent[i] != i:
                path.append(i)
                i = parent[i]
            for node in path:
                parent[node] = i
            return i
            
        def union(root_u: int, root_v: int) -> None:
            if rank[root_u] < rank[root_v]:
                parent[root_u] = root_v
            elif rank[root_u] > rank[root_v]:
                parent[root_v] = root_u
            else:
                parent[root_v] = root_u
                rank[root_u] += 1
                
        ans = []
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)
            
            # Already in the same friend component
            if root_u == root_v:
                ans.append(True)
                continue
                
            # Check if merging component root_u and root_v connects any restricted pair
            can_merge = True
            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    can_merge = False
                    break
                    
            if can_merge:
                union(root_u, root_v)
                ans.append(True)
            else:
                ans.append(False)
                
        return ans
