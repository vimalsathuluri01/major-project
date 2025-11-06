#!/usr/bin/env python3
"""Test Phase 2 deployment accessibility and content"""
import urllib.request
import socket
import time
import json
from datetime import datetime

def test_deployment(url):
    """Test if deployment is accessible and contains expected content"""
    results = {
        "url": url,
        "test_time": datetime.now().isoformat(),
        "tests": []
    }
    
    # Test 1: Basic connectivity
    print(f"Testing: {url}")
    socket.setdefaulttimeout(15)
    
    try:
        print("Test 1: HTTP connectivity...")
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        status = response.status
        content_type = response.headers.get('Content-Type', '')
        html_content = response.read().decode('utf-8')
        
        results["tests"].append({
            "name": "HTTP Connectivity",
            "status": "PASS",
            "details": f"Status: {status}, Content-Type: {content_type}"
        })
        print(f"✅ HTTP {status} - Content-Type: {content_type}")
        
        # Test 2: HTML content validity
        print("\nTest 2: HTML content validation...")
        if '<html' in html_content.lower():
            results["tests"].append({
                "name": "HTML Validity",
                "status": "PASS",
                "details": f"HTML document received ({len(html_content)} bytes)"
            })
            print(f"✅ Valid HTML received ({len(html_content)} bytes)")
        else:
            results["tests"].append({
                "name": "HTML Validity",
                "status": "FAIL",
                "details": "Not a valid HTML document"
            })
            print("❌ Invalid HTML content")
            
        # Test 3: Check for Phase 2 components
        print("\nTest 3: Phase 2 component verification...")
        components_to_check = [
            ("TrendIndicator", "Trend Indicator component"),
            ("IndustryComparison", "Industry Comparison component"),
            ("AlternativeSuggestions", "Alternative Suggestions component"),
            ("SupplyChainMap", "Supply Chain Map component"),
            ("LifecycleChart", "Lifecycle Chart component"),
            ("ShareableInfographic", "Shareable Infographic component"),
            ("MethodologyPage", "Methodology Page component"),
        ]
        
        found_components = []
        missing_components = []
        
        for component, desc in components_to_check:
            if component in html_content:
                found_components.append(component)
                print(f"  ✅ {desc}")
            else:
                missing_components.append(component)
                print(f"  ⚠️  {desc} not found in HTML")
        
        results["tests"].append({
            "name": "Phase 2 Components",
            "status": "PASS" if len(found_components) >= 5 else "PARTIAL",
            "details": f"Found: {len(found_components)}/7 components",
            "found": found_components,
            "missing": missing_components
        })
        
        # Test 4: Check page title
        print("\nTest 4: Page title verification...")
        if "Transparent Sustainability Ratings" in html_content:
            results["tests"].append({
                "name": "Page Title",
                "status": "PASS",
                "details": "Correct branding found"
            })
            print("✅ Correct page title: 'Transparent Sustainability Ratings'")
        else:
            results["tests"].append({
                "name": "Page Title",
                "status": "FAIL",
                "details": "Expected title not found"
            })
            print("❌ Page title incorrect")
        
        # Test 5: Check for Supabase integration
        print("\nTest 5: Supabase integration check...")
        if "supabase" in html_content.lower():
            results["tests"].append({
                "name": "Supabase Integration",
                "status": "PASS",
                "details": "Supabase client code found"
            })
            print("✅ Supabase integration detected")
        else:
            results["tests"].append({
                "name": "Supabase Integration",
                "status": "WARNING",
                "details": "Supabase references not found"
            })
            print("⚠️  Supabase integration not detected")
        
        # Save HTML for inspection
        with open('/workspace/deployed-phase2-homepage.html', 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"\n📄 HTML saved to: /workspace/deployed-phase2-homepage.html")
        
        results["overall_status"] = "ACCESSIBLE"
        
    except urllib.error.HTTPError as e:
        error_msg = f"HTTP Error {e.code}: {e.reason}"
        results["tests"].append({
            "name": "HTTP Connectivity",
            "status": "FAIL",
            "details": error_msg
        })
        results["overall_status"] = "HTTP_ERROR"
        print(f"❌ {error_msg}")
        
    except urllib.error.URLError as e:
        error_msg = f"URL Error: {e.reason}"
        results["tests"].append({
            "name": "HTTP Connectivity",
            "status": "FAIL",
            "details": error_msg
        })
        results["overall_status"] = "CONNECTION_FAILED"
        print(f"❌ {error_msg}")
        
    except socket.timeout:
        results["tests"].append({
            "name": "HTTP Connectivity",
            "status": "FAIL",
            "details": "Connection timeout (15s)"
        })
        results["overall_status"] = "TIMEOUT"
        print("❌ Connection timeout")
        
    except Exception as e:
        error_msg = f"Unexpected error: {str(e)}"
        results["tests"].append({
            "name": "HTTP Connectivity",
            "status": "FAIL",
            "details": error_msg
        })
        results["overall_status"] = "ERROR"
        print(f"❌ {error_msg}")
    
    # Save results
    with open('/workspace/deployment-test-results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📊 Results saved to: /workspace/deployment-test-results.json")
    print(f"\n{'='*60}")
    print(f"OVERALL STATUS: {results.get('overall_status', 'UNKNOWN')}")
    print(f"{'='*60}")
    
    return results

if __name__ == "__main__":
    url = "https://nuee4o7wtp4l.space.minimax.io"
    test_deployment(url)
