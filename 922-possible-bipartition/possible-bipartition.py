class Solution:
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:
        # use a bfs and alternate, have two sets and add them to where they belong at a time
        graph = defaultdict(list)
        for u,v in dislikes:
            graph[u].append(v)
            graph[v].append(u)
        
        setA = set() # True
        setB = set() # False
        def bfs(i):
            prevSet = False
            q = deque([i])
            while q:
                # get the length of the q
                size = len(q)
                for _ in range(size):
                    # go over them check where they are
                    currSet  = not prevSet
                    child = q.popleft()
                    # if currSet == true child goes in the set A else setB
                    if currSet:
                        if child in setB:
                            return False
                        if child in setA:
                            continue
                        setA.add(child)
                    # if child == flase child goes to set B check set A 
                    else:
                        if child in setA:
                            return False
                        if child in setB:
                            continue
                        setB.add(child)
                    # add the children
                    for nei in graph[child]:
                        q.append(nei)

                prevSet = not prevSet

            return True

        ans = True
        for i in range(1,n+1):
            if i not in setA and i not in setB:
                ans = ans and bfs(i)

        return ans        
