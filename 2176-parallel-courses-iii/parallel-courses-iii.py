class Solution:
    def minimumTime(self, n: int, relations: list[list[int]], time: list[int]) -> int:
        arr = [0] * (n  + 1)
        inDegree = defaultdict(int)
        for i in range(1,n+1):
            arr[i] = time[i-1]
            inDegree[i]
        

        graph = defaultdict(list)
        for u,v in relations:
            graph[u].append(v)
            inDegree[v] += 1
        
        def dfs(node,memo):
            key = node
            if key in memo:
                return memo[key]
            # find the num months needed from me to children
            myTime = arr[node]
            # find children time 
            childTime  =  0 
            for nei in graph[node]:
                childTime = max (childTime,dfs(nei,memo))
            memo[key] = myTime + childTime
            return myTime + childTime


        # starts 
        memoz = {}
        start = []
        for k,v in inDegree.items():
            if v == 0:
                start.append(k)

        ans = 0
        for val in start:
            ans = max(ans,dfs(val,memoz))

        return ans
             