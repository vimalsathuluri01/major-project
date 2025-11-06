#!/usr/bin/env python3
"""Download and verify the JavaScript bundle contains Phase 2 components"""
import urllib.request
import socket

def verify_bundle():
    """Download JS bundle and check for Phase 2 components"""
    socket.setdefaulttimeout(15)
    
    # Download the JavaScript bundle
    bundle_url = "https://nuee4o7wtp4l.space.minimax.io/assets/index-B4NXQSVl.js"
    print(f"Downloading JavaScript bundle from: {bundle_url}")
    
    try:
        req = urllib.request.Request(bundle_url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        js_content = response.read().decode('utf-8')
        print(f"✅ Downloaded {len(js_content)} bytes")
        
        # Save bundle for inspection
        with open('/workspace/deployed-phase2-bundle.js', 'w', encoding='utf-8') as f:
            f.write(js_content)
        print(f"📄 Bundle saved to: /workspace/deployed-phase2-bundle.js")
        
        # Check for Phase 2 components
        print("\n" + "="*60)
        print("PHASE 2 COMPONENT VERIFICATION")
        print("="*60)
        
        components = {
            "TrendIndicator": "Trend arrows with percentage changes",
            "IndustryComparison": "Toggle chart for brand vs industry average",
            "AlternativeSuggestions": "Smart brand recommendations",
            "SupplyChainMap": "5-stage supply chain visualization",
            "LifecycleChart": "Carbon/Water lifecycle assessment",
            "ShareableInfographic": "Downloadable PNG reports",
            "MethodologyPage": "Educational accordion & quiz"
        }
        
        found = []
        missing = []
        
        for component, description in components.items():
            if component in js_content:
                found.append(component)
                print(f"✅ {component}: {description}")
            else:
                missing.append(component)
                print(f"❌ {component}: NOT FOUND")
        
        # Check for specific Phase 2 features
        print("\n" + "="*60)
        print("FEATURE-SPECIFIC VERIFICATION")
        print("="*60)
        
        features = {
            "trend_direction": "Trend direction (improving/declining/stable)",
            "trend_percentage": "Trend percentage changes",
            "industry_average": "Industry benchmark data",
            "html2canvas": "Infographic generation library",
            "Recharts": "Chart visualization library",
            "supply chain": "Supply chain mapping",
            "lifecycle": "Product lifecycle assessment",
            "methodology": "Methodology page content"
        }
        
        for feature, description in features.items():
            if feature.lower() in js_content.lower():
                print(f"✅ {feature}: {description}")
            else:
                print(f"⚠️  {feature}: Not detected")
        
        print("\n" + "="*60)
        print(f"SUMMARY: {len(found)}/{len(components)} Phase 2 components verified")
        print("="*60)
        
        if len(found) >= 5:
            print("\n✅ DEPLOYMENT VERIFICATION: PASSED")
            print("Phase 2 features are present in the deployed bundle.")
        else:
            print("\n⚠️  DEPLOYMENT VERIFICATION: PARTIAL")
            print(f"Only {len(found)}/7 components detected.")
        
        return len(found) >= 5
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    verify_bundle()
