import requests
import sys

BASE_URL = "http://127.0.0.1:5000"

def run_verification():
    print("Starting Verification...")

    # 1. Register Admin
    print("\n1. Registering Admin...")
    auth_data = {"username": "admin", "password": "adminpassword", "role": "admin"}
    try:
        resp = requests.post(f"{BASE_URL}/auth/register", json=auth_data)
        if resp.status_code == 201:
            print("   Success: Admin registered.")
        elif resp.status_code == 400 and "User already exists" in resp.text:
            print("   Info: Admin already exists.")
        else:
            print(f"   Failed: {resp.status_code} - {resp.text}")
    except requests.exceptions.ConnectionError:
        print("   Failed: Could not connect to server. Is it running?")
        return

    # 2. Login
    print("\n2. Logging in...")
    login_data = {"username": "admin", "password": "adminpassword"}
    resp = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    if resp.status_code != 200:
        print(f"   Failed to login: {resp.text}")
        return
    token = resp.json()['token']
    headers = {"Authorization": f"Bearer {token}"}
    print("   Success: Logged in.")

    # 3. Add Supplier
    print("\n3. Adding Supplier...")
    supplier_data = {"name": "Bosch", "contact_info": "contact@bosch.com", "address": "Germany"}
    resp = requests.post(f"{BASE_URL}/api/suppliers", json=supplier_data, headers=headers)
    if resp.status_code == 201:
        supplier_id = resp.json()['id']
        print(f"   Success: Supplier added (ID: {supplier_id}).")
    else:
        print(f"   Failed: {resp.text}")
        return

    # 4. Add Spare Part
    print("\n4. Adding Spare Part...")
    part_data = {
        "name": "Brake Pad",
        "category": "Brake",
        "price": 50.0,
        "quantity": 100,
        "supplier_id": supplier_id
    }
    resp = requests.post(f"{BASE_URL}/api/parts", json=part_data, headers=headers)
    if resp.status_code == 201:
        part_id = resp.json()['id']
        print(f"   Success: Part added (ID: {part_id}).")
    else:
        print(f"   Failed: {resp.text}")
        return

    # 5. Process Transaction
    print("\n5. Processing Transaction (Sale of 5 items)...")
    transaction_data = {
        "spare_part_id": part_id,
        "quantity": 5
    }
    resp = requests.post(f"{BASE_URL}/api/transactions", json=transaction_data, headers=headers)
    if resp.status_code == 201:
        print("   Success: Transaction completed.")
    else:
        print(f"   Failed: {resp.text}")
        return

    # 6. Verify Inventory Update
    print("\n6. Verifying Inventory Update...")
    resp = requests.get(f"{BASE_URL}/api/parts", headers=headers)
    parts = resp.json()
    part = next((p for p in parts if p['id'] == part_id), None)
    if part and part['quantity'] == 95:
        print("   Success: Inventory updated correctly to 95.")
    else:
        print(f"   Failed: Inventory is {part['quantity'] if part else 'Unknown'}, expected 95.")

if __name__ == "__main__":
    run_verification()
