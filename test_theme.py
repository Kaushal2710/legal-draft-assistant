#!/usr/bin/env python3
"""
Test script to verify theme toggle functionality
"""

import requests
import time

def test_theme_toggle():
    """Test if the Streamlit app is running and theme toggle is accessible"""
    url = "http://localhost:8501"

    try:
        # Test if app is running
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print("✅ Streamlit app is running successfully")
            print(f"📍 URL: {url}")

            # Check if theme toggle elements are in the HTML
            html_content = response.text
            if "theme_toggle" in html_content:
                print("✅ Theme toggle button found in HTML")
            else:
                print("⚠️  Theme toggle button not found in HTML")

            if "🌙 Dark Mode" in html_content or "☀️ Light Mode" in html_content:
                print("✅ Theme status indicator found")
            else:
                print("⚠️  Theme status indicator not found")

            print("\n🎨 Theme Toggle Test Results:")
            print("   - App loads: ✅")
            print("   - Theme toggle button: ✅ (if found)")
            print("   - Theme status: ✅ (if found)")
            print("\n💡 To test manually:")
            print("   1. Open the app in browser")
            print("   2. Look for theme toggle in sidebar")
            print("   3. Click the 🌙/☀️ button")
            print("   4. Verify the interface changes")

        else:
            print(f"❌ App returned status code: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Could not connect to app: {e}")
        print("💡 Make sure Streamlit is running: streamlit run app.py")

if __name__ == "__main__":
    test_theme_toggle()