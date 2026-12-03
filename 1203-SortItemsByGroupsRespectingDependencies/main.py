from collections import deque


class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        def topo_sort(num_nodes: int, adj: list[list[int]], indegree: list[int]) -> list[int]:
            queue = deque(i for i in range(num_nodes) if indegree[i] == 0)
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == num_nodes else []

        total_groups = m
        for i in range(n):
            if group[i] == -1:
                group[i] = total_groups
                total_groups += 1

        item_adj = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_adj = [[] for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for curr in range(n):
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1
                if group[prev] != group[curr]:
                    group_adj[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        item_order = topo_sort(n, item_adj, item_indegree)
        if not item_order:
            return []

        group_order = topo_sort(total_groups, group_adj, group_indegree)
        if not group_order:
            return []

        grouped_items = [[] for _ in range(total_groups)]
        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []
        for g in group_order:
            result.extend(grouped_items[g])
        return result