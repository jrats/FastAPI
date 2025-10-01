from fastapi import FastAPI, HTTPException
from models_store import Store, ItemList
from typing import List

stores_db : List[Store] = []

app = FastAPI()

######################### Store methods ###########################

# Get stores
@app.get('/stores', response_model=List[Store])
def get_stores():
    return stores_db

# Get store
@app.get('/stores/{store_id}', response_model=Store)
def get_store(store_id: int):
    for store in stores_db:
        if store.id == store_id:
            return store 
    raise HTTPException(status_code = 404, detail = "Store not found.")

# Add a store
@app.post('/create_store', response_model=Store)
def create_store(new_store: Store):
    for store in stores_db:
        if store.id == new_store.id:
            raise HTTPException(status_code=400, detail = "Store already exists.")
    stores_db.append(new_store)
    return new_store 

# Update a store
@app.put("/update_store/{store_id}", response_model=Store)
def update_store(store_id: int, updated_store: Store):
    for index, store in enumerate(stores_db):
        if store.id == store_id:
            stores_db[index] = updated_store
            return updated_store
    raise HTTPException(status_code=404, detail="Store not found")

# Delete a store
@app.delete("/delete_stores/{store_id}", response_model=Store)
def delete_store(store_id: int):
    for index, store in enumerate(stores_db):
        if store.id == store_id:
            del stores_db[index]
            return store
    raise HTTPException(status_code=404, detail ="Store not found")

##################### Item methods ############################

# Get store items
@app.get('/get_items/{store_id}')
def get_item(store_id: int):
    for store in stores_db:
        if store.id == store_id:
            return store.items
    raise HTTPException(status_code=404, detail = 'Store not found')

# Add an item to a store
@app.post('/add_item/{store_id}', response_model=Store)
def add_item(store_id: int, item: str):
    for store in stores_db:
        if store.id == store_id:
            if item in store.items:
                raise HTTPException(status_code=400, detail = 'Item already exists in the store.')
            store.items.append(item)
            return store
    raise HTTPException(status_code = 404, detail = "Store not found.")  

# Add multiple items to a store
@app.post('/add_items/{store_id}', response_model=Store)
def add_items(store_id: int, new_items: ItemList):
    for store in stores_db:
        if store.id == store_id:
            for i in store.items:
                if i in new_items.items:
                    raise HTTPException(status_code=400, detail = 'An item from the list already exists in the store.')
            store.items.extend(new_items.items)
            return store
    raise HTTPException(status_code = 404, detail = "Store not found.")  

# Update items in a store
@app.put('/update_items/{store_id}', response_model=Store)
def update_items(store_id: int, new_items: ItemList):
    for store in stores_db:
        if store.id == store_id:
            store.items = new_items
            return store
    raise HTTPException(status_code=404, detail = 'Store not found')

# Delete item in a store
@app.delete('/delete_item/{store_id}', response_model=Store)
def delete_item(store_id: int, item: str):
    for store in stores_db:
        if store.id == store_id:
            for i in store.items:
                if i == item:
                    store.items.remove(i)
                    return store
            raise HTTPException(status_code=404, detail = 'Item not found in store')
    raise HTTPException(status_code=404, detail = 'Store not found')
            
                    






