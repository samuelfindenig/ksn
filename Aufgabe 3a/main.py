






class Dijkstra:
    def __init__(self, vertices, start):
        self.start = start
        self.Q = vertices
        self.d = {}
        self.p = {}

        for key, _ in vertices.items():
            self.d[key] = (float('inf'))
            self.p[key] = None

        self.d[start] = 0
        self.p[start] = start

    def smallestDistanceInQ(self):
        smallest = [0, float('inf')]
        for key, distence in self.d.items():
            if distence < smallest[1] and key in self.Q:
                smallest = [key, distence]

        return smallest[0]

    def updateDistance(self, u, vID, vVal):
        if  self.d[u] + vVal < self.d[vID]:
            self.d[vID] = self.d[u] + vVal
            self.p[vID] = u

    def dijkstra(self):
        while self.Q:
            u = self.smallestDistanceInQ()
            for vID, vVal in self.Q[u].items():
                if vID in self.Q:
                    self.updateDistance(u,vID,vVal)
            self.Q.pop(u)

    def pathToVertex(self, id):
        path = []
        while id != self.start:
            path.append(str(id))
            id = self.p[id]

        path.append(str(self.start))
        path.reverse()
        return " -> ".join(path)


    def distanceToVertex(self, id):
        return self.d[id]








def devideMap(graph, withe, highte):
    points = []
    for i in range(highte):
        pointsInRow = []
        for j in range(withe):
            pointsInRow.append(int(str(graph[i])[j]))
        points.append(pointsInRow)
    return points



def genMapSqure(graph):
    vertices = {}
    patterns = [[-1, 0], [1, 0], [0, -1], [0, 1]]
    withe, highte = len(str(graph[0])), len(graph)
    points = devideMap(graph, withe, highte)

    for i in range(withe):
        for j in range(highte):
            nabors = {}
            for x,y in patterns:
                if 0 <= i + y < highte and 0 <= j + x < withe:
                    nabors[(i+y)*withe + j+x] = points[i+y][j+x]

            vertices[i*withe + j] = nabors

    return vertices



def main():
    assigedGraph = [
        24134,
        32154,
        32552,
        34465,
        45466
    ]

    print("#### 0 is at (0|0) -- 24 is at (5|5)")

    a = Dijkstra(genMapSqure(assigedGraph), 0)
    a.dijkstra()
    print(a.distanceToVertex(24))
    print(a.pathToVertex(24))




if __name__ == "__main__":
    main()






