#!/usr/bin/env python3
"""
Test script to verify backend is working properly
"""

import requests
import json
import os

def test_backend():
    """Test backend endpoints"""
    base_url = "http://localhost:8000"
    
    print("🔍 Testing OMR Backend...")
    print("=" * 50)
    
    # Test 1: Health check
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ Health check: PASSED")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health check: FAILED (Status: {response.status_code})")
            return False
    except Exception as e:
        print(f"❌ Health check: FAILED (Error: {e})")
        return False
    
    # Test 2: Analytics endpoint
    try:
        response = requests.get(f"{base_url}/analytics")
        if response.status_code == 200:
            print("✅ Analytics endpoint: PASSED")
            data = response.json()
            print(f"   Total sheets: {data.get('total_sheets', 0)}")
        else:
            print(f"❌ Analytics endpoint: FAILED (Status: {response.status_code})")
    except Exception as e:
        print(f"❌ Analytics endpoint: FAILED (Error: {e})")
    
    # Test 3: Results endpoint
    try:
        response = requests.get(f"{base_url}/results?limit=5")
        if response.status_code == 200:
            print("✅ Results endpoint: PASSED")
            data = response.json()
            print(f"   Results count: {len(data.get('results', []))}")
        else:
            print(f"❌ Results endpoint: FAILED (Status: {response.status_code})")
    except Exception as e:
        print(f"❌ Results endpoint: FAILED (Error: {e})")
    
    # Test 4: Upload endpoint (with test file)
    test_files = []
    if os.path.exists("test_sheets"):
        test_files = [f for f in os.listdir("test_sheets") if f.endswith(('.jpg', '.jpeg', '.png'))]
    
    if test_files:
        try:
            test_file_path = os.path.join("test_sheets", test_files[0])
            with open(test_file_path, 'rb') as f:
                files = {'files': (test_files[0], f, 'image/jpeg')}
                response = requests.post(f"{base_url}/upload-sheets", files=files)
            
            if response.status_code == 200:
                print("✅ Upload endpoint: PASSED")
                data = response.json()
                print(f"   Processed: {data.get('processed', 0)} files")
                print(f"   Errors: {len(data.get('errors', []))}")
            else:
                print(f"❌ Upload endpoint: FAILED (Status: {response.status_code})")
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"❌ Upload endpoint: FAILED (Error: {e})")
    else:
        print("⚠️  Upload test: SKIPPED (No test files found)")
    
    print("=" * 50)
    print("🎯 Backend test completed!")
    return True

if __name__ == "__main__":
    test_backend()
