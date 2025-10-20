INF=float('inf')

n=int(input("Enter number of nodes: "))
nodes=[]
for i in range(n):
    nodes.append(input((f"Enter node[{i+1}]: ")))

cost=[[0 if i==j else INF for j in range(n) ]for i in range(n)]
for i in range(n):
    for j in range(i+1,n):
        val=input(f'Enter distance between {nodes[i]} and {nodes[j]}: ')
        if val.lower()=='inf':
            c=INF
        else:
            c=float(val)
        cost[i][j]=cost[j][i]=c

print("Cost Matrix: \n")
for i in range(n):
    print(f"{nodes[i]}:{cost[i]}")

distance_vector=[list(row) for row in cost]
next_hop=[[j if cost[i][j]!=INF and i!=j else None for j in range(n)]for i in range(n)]

def distance_vector_routing():
    updated=True
    iteration=0
    while updated:
        iteration+=1
        updated=False
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if distance_vector[i][j]>cost[i][k]+distance_vector[k][j]:
                        distance_vector[i][j]=cost[i][k]+distance_vector[k][j]
                        next_hop[i][j]=k
                        updated=True
        print(f"\nIteration {iteration}:")
        print_table()

def print_table():
    for i in range(n):

        print(f"Routing table for {nodes[i]}:\n")
        print(f"Destination\tCost\tNext Hop\n")
        for j in range(n):
            nh=nodes[next_hop[i][j]] if next_hop[i][j] else None
            cost_display=distance_vector[i][j] if distance_vector!=INF else 'inf'
            print(f"{nodes[j]}\t{cost_display}\t{nh}\n")

distance_vector_routing()

