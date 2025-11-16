#!/usr/bin/env python3
"""
Quick test script for AI Wiki Quiz Generator
Run this after starting the backend to verify endpoints work
"""

import requests
import json
import sys

BASE_URL = "http://localhost:8001"

def test_health():
    """Test root endpoint"""
    print("\n✓ Testing health endpoint...")
    resp = requests.get(f"{BASE_URL}/")
    print(f"  Status: {resp.status_code}")
    print(f"  Response: {resp.json()}")
    return resp.status_code == 200

def test_history():
    """Test history endpoint"""
    print("\n✓ Testing history endpoint...")
    resp = requests.get(f"{BASE_URL}/history")
    print(f"  Status: {resp.status_code}")
    print(f"  Quizzes: {len(resp.json())}")
    return resp.status_code == 200

def test_generate():
    """Test quiz generation"""
    print("\n✓ Testing quiz generation...")
    url = "https://en.wikipedia.org/wiki/Python_(programming_language)"
    payload = {"url": url, "num_questions": 3}
    
    print(f"  Generating quiz from: {url}")
    resp = requests.post(f"{BASE_URL}/generate_quiz", json=payload)
    
    if resp.status_code != 200:
        print(f"  ✗ Error: {resp.status_code}")
        print(f"  Message: {resp.text}")
        return False
    
    data = resp.json()
    print(f"  ✓ Quiz generated!")
    print(f"    Title: {data.get('title', 'N/A')}")
    print(f"    Questions: {data.get('num_questions', 0)}")
    print(f"    Summary: {data.get('summary', 'N/A')[:100]}...")
    
    return True

def main():
    print("=" * 60)
    print("AI Wiki Quiz Generator - API Test")
    print("=" * 60)
    
    tests = [
        ("Health Check", test_health),
        ("History Endpoint", test_history),
        ("Quiz Generation", test_generate),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"  ✗ Error: {str(e)}")
            results.append((name, False))
    
    print("\n" + "=" * 60)
    print("Test Summary:")
    print("=" * 60)
    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"  {status}: {name}")
    
    all_passed = all(passed for _, passed in results)
    print("\n" + ("✓ All tests passed!" if all_passed else "✗ Some tests failed"))
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
