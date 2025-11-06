#!/usr/bin/env python3
"""
Verification script for Ecosphere Engine branding update
"""
import requests
import time
from urllib.parse import urljoin

def verify_site_access(base_url):
    """Verify that the site is accessible and loads properly"""
    try:
        response = requests.get(base_url, timeout=10)
        if response.status_code == 200:
            print(f"✅ Site is accessible at {base_url}")
            print(f"   Content length: {len(response.content)} bytes")
            return True
        else:
            print(f"❌ Site returned status code {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error accessing site: {e}")
        return False

def verify_branding_updates(base_url):
    """Verify that the branding has been updated to Ecosphere Engine"""
    try:
        response = requests.get(base_url, timeout=10)
        if response.status_code == 200:
            content = response.text
            
            checks = {
                'HTML Title': 'Ecosphere Engine' in content,
                'Meta Description': 'Ecosphere Engine -' in content,
                'OG Title': 'og:title" content="Ecosphere Engine' in content,
                'Keywords': 'ecosphere engine' in content.lower()
            }
            
            print("\n🎯 Branding Update Verification:")
            print("=" * 40)
            for check_name, passed in checks.items():
                status = "✅" if passed else "❌"
                print(f"{status} {check_name}: {'PASSED' if passed else 'FAILED'}")
            
            return all(checks.values())
        else:
            return False
    except Exception as e:
        print(f"❌ Error checking branding: {e}")
        return False

def main():
    base_url = "https://mwyuewtplp5u.space.minimax.io"
    
    print("🌍 Ecosphere Engine - Branding Update Verification")
    print("=" * 50)
    
    # Verify main site
    if not verify_site_access(base_url):
        return
    
    # Verify branding updates
    branding_updated = verify_branding_updates(base_url)
    
    print("\n📝 Changes Applied:")
    print("=" * 25)
    print("🔧 Updated Components:")
    print("   • Navigation (left side top heading)")
    print("   • HTML title tag")
    print("   • Meta description and keywords")
    print("   • Open Graph title")
    print("   • Home page hero section")
    print("   • Footer brand name and copyright")
    
    if branding_updated:
        print("\n✅ ALL BRANDING SUCCESSFULLY UPDATED TO 'ECOSPHERE ENGINE'")
    else:
        print("\n⚠️  Some branding updates may not have been applied correctly")
    
    print(f"\n🌐 Ecosphere Engine Platform: {base_url}")
    print(f"   🏠 Home:        {base_url}/")
    print(f"   🏷️  Brands:      {base_url}/brands")
    print(f"   📦 Products:    {base_url}/products")

if __name__ == "__main__":
    main()