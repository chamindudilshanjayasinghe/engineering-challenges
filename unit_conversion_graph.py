from collections import defaultdict, deque

def parse_facts(facts):
    """
    Step 1: Build the Graph.
    This function takes a list of facts and creates our network (graph) of units.
    """
    
    # We use 'defaultdict(list)' instead of a normal dictionary.
    # Why? It automatically creates an empty list if a unit is not in the dictionary yet.
    # This saves us from writing extra code to check if the key exists.
    graph = defaultdict(list)
    
    for left_unit, multiplier, right_unit in facts:
        # 1. Forward connection (e.g., meter to foot)
        # We save the target unit and how much to multiply by.
        graph[left_unit].append((right_unit, multiplier))
        
        # 2. Backward connection (e.g., foot to meter)
        # Why? If we know 1 meter = 3.28 feet, we must also know 1 foot = (1 / 3.28) meters.
        # This allows us to convert in both directions.
        graph[right_unit].append((left_unit, 1.0 / multiplier))
        
    return graph

def answer_query(graph, query):
    """
    Step 2: Search the Graph.
    This function takes the graph and a single query, and finds the conversion result using BFS.
    """
    starting_amount, from_unit, to_unit = query
    
    # If the requested units are not in our graph at all, we cannot convert them.
    # Why? Returning None immediately saves time.
    if from_unit not in graph or to_unit not in graph:
        return None
        
    # We use 'deque' (Double-Ended Queue) instead of a normal Python list.
    # Why? Deque is much faster when removing items from the front (popleft).
    queue = deque()
    
    # We put our starting point in the queue. 
    # It holds a tuple: (current_unit, current_amount)
    queue.append((from_unit, starting_amount))
    
    # We use a 'set' to keep track of the units we have already checked.
    # Why? A set prevents us from checking the same unit twice, which stops infinite loops.
    visited = set()
    
    while queue:
        # Take the first item out of the front of the queue to process it.
        current_unit, current_amount = queue.popleft()
        
        # Check for success: Have we reached the target unit?
        # If yes, we are finished! Return the calculated amount.
        if current_unit == to_unit:
            return current_amount
            
        # Add the current unit to our 'visited' list so we do not process it again.
        visited.add(current_unit)
        
        # Look at all the connected roads (edges) for the current unit.
        for neighbor_unit, multiplier in graph[current_unit]:
            
            # Only explore this connected unit if we haven't visited it yet.
            if neighbor_unit not in visited:
                # Calculate the new amount by multiplying it by the edge's multiplier.
                new_amount = current_amount * multiplier
                
                # Add this new unit and new amount to the back of the queue to check later.
                queue.append((neighbor_unit, new_amount))
                
    # If the queue becomes empty and we never found the target unit, 
    # it means there is no path between them (e.g., meters to hours).
    return None

# ==========================================
# Testing the code with the video's example
# ==========================================

# 1. Provide the facts
facts = [
    ("m", 3.28, "ft"),
    ("ft", 12.0, "in"),
    ("hr", 60.0, "min"),
    ("min", 60.0, "sec")
]

# Build the graph
my_graph = parse_facts(facts)

# 2. Test successful query (2 meters to inches)
query1 = (2.0, "m", "in")
result1 = answer_query(my_graph, query1)
print(f"Result 1: {result1} inches")  # Should print ~78.72

# 3. Test reverse query (13 inches to meters)
query2 = (13.0, "in", "m")
result2 = answer_query(my_graph, query2)
print(f"Result 2: {result2} meters")

# 4. Test failed query (meters to hours)
query3 = (2.0, "m", "hr")
result3 = answer_query(my_graph, query3)
print(f"Result 3: {result3}")  # Should print None