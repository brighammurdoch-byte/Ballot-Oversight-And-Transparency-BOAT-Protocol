import networkx as nx
import json
import requests

# create graph
exchange_rates = nx.DiGraph()

url = 'https://api.coingecko.com/api/v3/simple/price?ids=ethereum,bitcoin,litecoin,ripple,cardano,bitcoin-cash,eos&vs_currencies=eth,btc,ltc,xrp,ada,bch,eos'
response = requests.get(url)
rates = response.json()

# add edges
for i in rates:
    print(rates[i])
    if (i == "bitcoin"):
        ticker = 'btc'
    if (i == "bitcoin-cash"):
        ticker = 'bch'
    if (i == "cardano"):
        ticker = 'ada'
    if (i == "ripple"):
        ticker = 'xrp'
    if (i == "eos"):
        ticker = 'eos'
    if (i == "litecoin"):
        ticker = 'ltc'
    if (i == "ethereum"):
        ticker = 'eth'
    for j in rates[i]:
        exchange_rates.add_weighted_edges_from([(ticker, j, rates[i][j])])

print("Graph Built")
print(exchange_rates.nodes)

#Set max and min variables
max_weight = None
max_path = None
min_weight = None
min_path = None

#Look through paths for arbitrage
for start_node in exchange_rates.nodes:
    for end_node in exchange_rates.nodes:
        print("Paths from " + str(start_node) + " to " + str(end_node) + ":")
       
        for path in nx.all_simple_paths(exchange_rates, start_node, end_node):

                #Calculate weight of path
                calc_weight = 1
                for node in range(0, len(path) -1):
                    calc_weight = exchange_rates[path[node]][path[node+1]]['weight'] * calc_weight

                # Calculate weight of reverse path
                rev_weight = 1
                try:    
                    for node in range(len(path) -1, 0, -1):
                        rev_weight = exchange_rates[path[node]][path[node-1]]['weight'] * rev_weight
                    # if no return path        
                except:
                    #print("No reverse path.")
                    break

                # Print paths
                print(path, end = " ")
                print(calc_weight)
                print(path[::-1], end = " ")
                print(rev_weight)
               
                path_weight = calc_weight * rev_weight
                print("Path weight: " + str(path_weight))

                #Set and determin max and min
                if max_weight == None:
                    max_weight = path_weight
                    max_path = path
                elif min_weight == None:
                    min_weight = path_weight
                    min_path = path
                elif path_weight > max_weight:
                    max_weight = path_weight
                    max_path = path
                elif path_weight < min_weight:
                    min_weight = path_weight
                    min_path = path

                    
# Output min and max           
print("Min Path: " + str(min_path) + str(min_path[::1]) + ", " + str(min_weight))
print("Max Path: " + str(max_path) + str(max_path[::1]) + ", " + str(max_weight))