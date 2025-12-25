import threading
from concurrent.futures import ThreadPoolExecutor

def my_func(input):
    
    src = input['src']
    dest = input['dest']
        
    print(f"Reading from {src}")
    print(f"Transfoamtion ...")
    print(f"Writing to {dest}")
    
    return f"Done {src} to {dest}"
    
array = [
    {"src":"table-1", "dest":"tale-1"},
    {"src":"table-2", "dest":"tale-2"},
    {"src":"table-3", "dest":"tale-3"}
]

with ThreadPoolExecutor (max_workers=3) as executor:
    my_futures = executor.map(my_func,array)

print(f"The result as follow -> {list(my_futures)}")