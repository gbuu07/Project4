### Your NAMES:
# Gia Buu Luong
# Aymaan Changai Mangalote
from tkinter import *
from Stack import *
from Queue import *
from Heap import *
import sys


class Vertex:
    def __init__(self, i, j):
        self.i = i
        self.j = j
        self.visited = False

    def __str__(self):
        return f"({self.i},{self.j})"


class Edge:
    def __init__(self, source, destination, weight):
        self.source = source
        self.destination = destination
        self.weight = weight

    def __lt__(self, other):
        return self.weight < other.weight

    def __gt__(self, other):
        return self.weight > other.weight


class Graph:
    def __init__(self, nx, ny):
        self.nx = nx
        self.ny = ny
        self.nVertex = nx * ny
        self.vertices = []
        for j in range(ny):
            for i in range(nx):
                self.vertices.append(Vertex(i, j))
        self.adjMat = [[0] * self.nVertex for _ in range(self.nVertex)]

    def getnVertex(self):
        return self.nVertex

    def addEdge(self, source, destination, weight=1):
        self.adjMat[source][destination] = weight
        self.adjMat[destination][source] = weight

    def form2DGrid(self):
        for j in range(self.ny):
            for i in range(self.nx):
                node = j * self.nx + i
                if i < self.nx - 1:
                    self.addEdge(node, node + 1, 1)
                if j < self.ny - 1:
                    self.addEdge(node, node + self.nx, 1)

    def displayInfoGraph(self):
        total = 0
        print("\nList of edges + weights:")
        for i in range(self.nVertex):
            for j in range(i + 1, self.nVertex):
                weight = self.adjMat[i][j]
                if weight != 0:
                    print(self.vertices[i], "<==>", self.vertices[j], weight)
                    total += weight
        print("Total weight:", total)
        return total

    def displayAdjMat(self):
        print("\nMatrix:")
        for row in self.adjMat:
            print(*row)

    def getAdjUnvisitedNode(self, v):
        for j in range(self.nVertex):
            if self.adjMat[v][j] != 0 and not self.vertices[j].visited:
                return j
        return -1
    def resetVisited(self):
        for vertex in self.vertices:
            vertex.visited = False

    def dfs(self, start):
        mst = Graph(self.nx, self.ny)
        stack = Stack()
        self.vertices[start].visited = True
        stack.push(start)
        while not stack.isEmpty():
            current = stack.peek()
            v = self.getAdjUnvisitedNode(current)
            if v == -1:
                stack.pop()
            else:
                self.vertices[v].visited = True
                mst.addEdge(current, v, self.adjMat[current][v])
                stack.push(v)
        self.resetVisited()
        return mst

    def bfs(self, start):
        mst = Graph(self.nx, self.ny)
        queue = Queue(self.nVertex)
        self.vertices[start].visited = True
        queue.enqueue(start)
        while not queue.isEmpty():
            current = queue.dequeue()
            v = self.getAdjUnvisitedNode(current)
            while v != -1:
                self.vertices[v].visited = True
                mst.addEdge(current, v, self.adjMat[current][v])
                queue.enqueue(v)
                v = self.getAdjUnvisitedNode(current)
        self.resetVisited()
        return mst

    def load2DGrid(self, filename):
        try:
            with open(filename, "r") as file:
                for line in file:
                    if line.strip():
                        source, destination, weight = map(int, line.split())
                        self.addEdge(source, destination, weight)
        except FileNotFoundError:
            print("File does not exist:", filename)
            sys.exit(0)

    def mstw(self, start):
        mst = Graph(self.nx, self.ny)
        heap = Heap()
        self.resetVisited()
        current = start
        self.vertices[current].visited = True
        count = 0

        while count < self.nVertex - 1:
            # Add edges from the current vertex to unvisited neighbors.
            for v in range(self.nVertex):
                weight = self.adjMat[current][v]
                if weight != 0 and not self.vertices[v].visited:
                    heap.insert(Edge(current, v, weight))

            # Ignore edges whose destination has already been visited.
            edge = heap.remove()
            while edge is not None and self.vertices[edge.destination].visited:
                edge = heap.remove()
            if edge is None:
                break

            mst.addEdge(edge.source, edge.destination, edge.weight)
            current = edge.destination
            self.vertices[current].visited = True
            count += 1

        self.resetVisited()
        return mst

    @staticmethod
    def toTkinter(x,y,xmin,xmax,ymin,ymax,width,height):
        i=int((x-xmin)*(width)/(xmax-xmin))
        j=int((ymax-y)*(height)/(ymax-ymin))
        return i,j

    def plot(self, color):
        root = Tk()
        w = 80 * self.nx
        h = 80 * self.ny
        canvas = Canvas(root, width=w, height=h, bg="white")
        canvas.pack()
        points = []
        for vertex in self.vertices:
            points.append(Graph.toTkinter(vertex.i, vertex.j, -1,
                          self.nx, -1, self.ny, w, h))

        for i in range(self.nVertex):
            for j in range(i + 1, self.nVertex):
                weight = self.adjMat[i][j]
                if weight != 0:
                    x1, y1 = points[i]
                    x2, y2 = points[j]
                    canvas.create_line(x1, y1, x2, y2, width=3*weight, fill=color)

        for x, y in points:
            canvas.create_oval(x-10, y-10, x+10, y+10, fill=color, outline=color)
        root.mainloop()
