from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # Sort tickets in reverse order and build adjacency list
        # This allows us to pop the lexicographically smallest destination in O(1) time
        targets = defaultdict(list)
        for src, dst in sorted(tickets, reverse=True):
            targets[src].append(dst)
            
        res = []
        
        def dfs(airport):
            while targets[airport]:
                next_airport = targets[airport].pop()
                dfs(next_airport)
            res.append(airport)
            
        dfs("JFK")
        return res[::-1]  # Reverse to get the correct chronological order    