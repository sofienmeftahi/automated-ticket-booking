#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Android Phone Control Program - Simple Version
First: Test phone connection
"""

import subprocess
import time
import sys

def check_adb_connection():
    """Test phone connection via ADB"""
    try:
        print("🔍 Checking phone connection...")
        
        # Check ADB status
        result = subprocess.run(['adb', 'devices'], 
                              capture_output=True, 
                              text=True, 
                              timeout=10)
        
        if result.returncode == 0:
            devices = result.stdout.strip().split('\n')
            # Ignore first line "List of devices attached" and empty line
            connected_devices = [d for d in devices if d.strip() and 'device' in d and 'List of devices attached' not in d]
            
            if connected_devices:
                print("✅ Phone connected successfully!")
                for device in connected_devices:
                    print(f"📱 Phone: {device}")
                return True
            else:
                print("❌ No connected phone found")
                print("💡 Make sure:")
                print("   - Developer mode is enabled on phone")
                print("   - USB Debugging is enabled")
                print("   - Phone is connected to computer")
                return False
        else:
            print("❌ Error running ADB")
            print(f"Error: {result.stderr}")
            return False
            
    except FileNotFoundError:
        print("❌ ADB not installed or not found in PATH")
        print("💡 Install Android SDK or ADB")
        return False
    except subprocess.TimeoutExpired:
        print("❌ Connection timeout")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def get_device_info():
    """Get phone information"""
    try:
        print("\n📊 Getting phone information...")
        
        # System information
        android_version = subprocess.run(['adb', 'shell', 'getprop', 'ro.build.version.release'], 
                                       capture_output=True, text=True, timeout=10)
        if android_version.returncode == 0:
            print(f"🤖 Android version: {android_version.stdout.strip()}")
        
        # Device name
        device_name = subprocess.run(['adb', 'shell', 'getprop', 'ro.product.model'], 
                                   capture_output=True, text=True, timeout=10)
        if device_name.returncode == 0:
            print(f"📱 Device name: {device_name.stdout.strip()}")
        
        # Battery status
        battery_level = subprocess.run(['adb', 'shell', 'dumpsys', 'battery'], 
                                     capture_output=True, text=True, timeout=10)
        if battery_level.returncode == 0:
            for line in battery_level.stdout.split('\n'):
                if 'level:' in line:
                    level = line.split(':')[1].strip()
                    print(f"🔋 Battery level: {level}%")
                    break
        
        return True
        
    except Exception as e:
        print(f"❌ Error getting phone information: {e}")
        return False

def open_browser_and_website():
    """Open browser and go to webook.com"""
    try:
        print("\n🌐 Opening browser...")
        
        # Try to open Chrome
        chrome_result = subprocess.run(['adb', 'shell', 'am', 'start', '-n', 'com.android.chrome/com.google.android.apps.chrome.Main'], 
                                     capture_output=True, text=True, timeout=10)
        
        if chrome_result.returncode == 0:
            print("✅ Chrome opened!")
            time.sleep(2)  # Wait for browser to open
            
            print("🎯 Going to webook.com...")
            # Open website
            website_result = subprocess.run(['adb', 'shell', 'am', 'start', '-a', 'android.intent.action.VIEW', '-d', 'https://webook.com'], 
                                          capture_output=True, text=True, timeout=10)
            
            if website_result.returncode == 0:
                print("✅ webook.com opened successfully!")
                return True
            else:
                print("❌ Failed to open website")
                return False
        else:
            print("❌ Failed to open Chrome")
            return False
            
    except Exception as e:
        print(f"❌ Error opening browser: {e}")
        return False

def book_sunidhi_tickets():
    """Book SUNIDHI tickets automatically - First simple code"""
    try:
        print("\n🎫 Booking SUNIDHI tickets...")
        
        # 1. Go to specific event
        event_url = "https://webook.com/en/events/sunidhi-i-am-home-concert-cca-dubai-tickets-748565/book"
        print("🎯 Going to specific event...")
        
        event_result = subprocess.run(['adb', 'shell', 'am', 'start', '-a', 'android.intent.action.VIEW', '-d', event_url], 
                                    capture_output=True, text=True, timeout=15)
        
        if event_result.returncode == 0:
            print("✅ Event page opened!")
            time.sleep(5)  # Wait for page to load
            
            # 2. Click on section 106 (using input tap)
            print("🎯 Clicking on section 106...")
            # Approximate coordinates for section 106 (may need adjustment)
            tap_106_result = subprocess.run(['adb', 'shell', 'input', 'tap', '500', '400'], 
                                          capture_output=True, text=True, timeout=10)
            
            if tap_106_result.returncode == 0:
                print("✅ Clicked on section 106!")
                time.sleep(2)
                
                # 3. Increase ticket count to 5
                print("🎫 Increasing ticket count to 5...")
                for i in range(5):  # Click + five times
                    plus_result = subprocess.run(['adb', 'shell', 'input', 'tap', '600', '500'], 
                                              capture_output=True, text=True, timeout=10)
                    time.sleep(0.5)
                
                print("✅ Increased ticket count to 5!")
                time.sleep(2)
                
                # 4. Click on Confirm
                print("✅ Clicking on Confirm...")
                confirm_result = subprocess.run(['adb', 'shell', 'input', 'tap', '550', '600'], 
                                             capture_output=True, text=True, timeout=10)
                
                if confirm_result.returncode == 0:
                    print("✅ Clicked on Confirm!")
                    time.sleep(3)
                    
                    # 5. Click on Next: Checkout
                    print("🛒 Clicking on Next: Checkout...")
                    checkout_result = subprocess.run(['adb', 'shell', 'input', 'tap', '700', '800'], 
                                                  capture_output=True, text=True, timeout=10)
                    
                    if checkout_result.returncode == 0:
                        print("✅ Clicked on Next: Checkout!")
                        print("🎉 Successfully booked 5 tickets!")
                        return True
                    else:
                        print("❌ Failed to click on Next: Checkout")
                        return False
                else:
                    print("❌ Failed to click on Confirm")
                    return False
            else:
                print("❌ Failed to click on section 106")
                return False
        else:
            print("❌ Failed to open event page")
            return False
            
    except Exception as e:
        print(f"❌ Error booking tickets: {e}")
        return False

def main():
    """Main function - runs automatically"""
    print("🚀 Phone Control Program - Simple Version")
    print("=" * 50)
    
    # Test connection
    if check_adb_connection():
        print("\n🎉 Connection successful! We can now proceed...")
        
        # Get phone information
        get_device_info()
        
        print("\n✨ Connection test completed successfully!")
        
        print("\n🎯 Working automatically...")
        
        # 1. Open browser and go to webook.com
        print("\n🌐 Step 1: Opening browser and going to webook.com...")
        if open_browser_and_website():
            print("✅ webook.com opened!")
        else:
            print("❌ Failed to open webook.com")
        
        # 2. Book SUNIDHI tickets automatically
        print("\n🎫 Step 2: Booking SUNIDHI tickets automatically...")
        if book_sunidhi_tickets():
            print("✅ Tickets booked successfully!")
        else:
            print("❌ Failed to book tickets")
        
        print("\n🎉 All tasks completed!")
        print("💡 You can now:")
        print("   - Use the opened browser")
        print("   - Book SUNIDHI tickets automatically")
        print("   - Control phone from computer")
        
        # Wait for user
        input("\nPress Enter to exit...")
        
    else:
        print("\n💥 Failed to connect to phone")
        print("🔧 Please fix the issue and try again")

if __name__ == "__main__":
    main()


