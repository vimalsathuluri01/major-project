#!/usr/bin/env python3
"""
Phase 3A Deployment Verification Script
Tests basic connectivity and key features of the deployed application
"""

import requests
import json
import time
from urllib.parse import urljoin

class Phase3AVerifier:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.results = []
        
    def log_result(self, test_name, status, details=""):
        """Log test result"""
        result = {
            "test": test_name,
            "status": status,
            "details": details,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        self.results.append(result)
        status_symbol = "✅" if status == "PASS" else "❌" if status == "FAIL" else "⚠️"
        print(f"{status_symbol} {test_name}: {status}")
        if details:
            print(f"   {details}")
    
    def test_basic_connectivity(self):
        """Test if the deployment is accessible"""
        try:
            response = self.session.get(self.base_url, timeout=10)
            if response.status_code == 200:
                html_size = len(response.text)
                self.log_result("Basic Connectivity", "PASS", 
                              f"HTTP {response.status_code}, HTML size: {html_size:,} bytes")
                return True
            else:
                self.log_result("Basic Connectivity", "FAIL", 
                              f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_result("Basic Connectivity", "FAIL", str(e))
            return False
    
    def test_page_accessibility(self):
        """Test accessibility of key pages"""
        pages = [
            ("/", "Homepage"),
            ("/business", "B2B Enterprise Page"),
            ("/api", "API Playground"),
            ("/calculator", "Carbon Calculator"),
            ("/login", "Login Page"),
            ("/signup", "Signup Page"),
            ("/brands", "Brands Page"),
            ("/products", "Products Page"),
            ("/analytics", "Analytics Page")
        ]
        
        accessible_pages = 0
        for path, name in pages:
            try:
                url = urljoin(self.base_url, path)
                response = self.session.get(url, timeout=10)
                if response.status_code == 200:
                    self.log_result(f"Page: {name}", "PASS", f"Accessible at {path}")
                    accessible_pages += 1
                else:
                    self.log_result(f"Page: {name}", "FAIL", 
                                  f"HTTP {response.status_code} at {path}")
            except Exception as e:
                self.log_result(f"Page: {name}", "FAIL", f"Error: {str(e)}")
        
        return accessible_pages, len(pages)
    
    def test_html_structure(self):
        """Test HTML structure and key elements"""
        try:
            response = self.session.get(self.base_url, timeout=10)
            html = response.text
            
            # Check for React app mount
            if 'id="root"' in html:
                self.log_result("React App Mount", "PASS", "Root element found")
            else:
                self.log_result("React App Mount", "FAIL", "Root element not found")
            
            # Check for main CSS/JS bundle
            if '/assets/' in html and '.js' in html:
                self.log_result("Asset Loading", "PASS", "JS/CSS assets referenced")
            else:
                self.log_result("Asset Loading", "FAIL", "Assets not properly referenced")
            
            # Check page title
            if "Transparent Sustainability Ratings" in html:
                self.log_result("Page Title", "PASS", "Correct branding found")
            else:
                self.log_result("Page Title", "WARN", "Branding title not found in HTML")
                
        except Exception as e:
            self.log_result("HTML Structure", "FAIL", str(e))
    
    def test_asset_loading(self):
        """Test if main assets load correctly"""
        try:
            # Get homepage HTML to find asset URLs
            response = self.session.get(self.base_url, timeout=10)
            html = response.text
            
            # Extract JS bundle URL
            import re
            js_match = re.search(r'/assets/index-[^"]+\.js', html)
            css_match = re.search(r'/assets/index-[^"]+\.css', html)
            
            if js_match:
                js_url = urljoin(self.base_url, js_match.group())
                js_response = self.session.get(js_url, timeout=10)
                if js_response.status_code == 200:
                    js_size = len(js_response.content)
                    self.log_result("JavaScript Bundle", "PASS", 
                                  f"Loaded successfully ({js_size:,} bytes)")
                else:
                    self.log_result("JavaScript Bundle", "FAIL", 
                                  f"HTTP {js_response.status_code}")
            else:
                self.log_result("JavaScript Bundle", "FAIL", "JS bundle URL not found")
            
            if css_match:
                css_url = urljoin(self.base_url, css_match.group())
                css_response = self.session.get(css_url, timeout=10)
                if css_response.status_code == 200:
                    css_size = len(css_response.content)
                    self.log_result("CSS Bundle", "PASS", 
                                  f"Loaded successfully ({css_size:,} bytes)")
                else:
                    self.log_result("CSS Bundle", "FAIL", 
                                  f"HTTP {css_response.status_code}")
            else:
                self.log_result("CSS Bundle", "FAIL", "CSS bundle URL not found")
                
        except Exception as e:
            self.log_result("Asset Loading", "FAIL", str(e))
    
    def test_phase3a_features(self):
        """Test for Phase 3A specific content"""
        try:
            # Test Business page
            business_response = self.session.get(urljoin(self.base_url, "/business"), timeout=10)
            if business_response.status_code == 200:
                if "Enterprise" in business_response.text or "B2B" in business_response.text:
                    self.log_result("Business Page Content", "PASS", "Enterprise content detected")
                else:
                    self.log_result("Business Page Content", "WARN", "Business content not detected")
            
            # Test API page
            api_response = self.session.get(urljoin(self.base_url, "/api"), timeout=10)
            if api_response.status_code == 200:
                if "API" in api_response.text or "Developer" in api_response.text:
                    self.log_result("API Page Content", "PASS", "API content detected")
                else:
                    self.log_result("API Page Content", "WARN", "API content not detected")
            
            # Test Calculator page
            calc_response = self.session.get(urljoin(self.base_url, "/calculator"), timeout=10)
            if calc_response.status_code == 200:
                if "Carbon" in calc_response.text or "Calculator" in calc_response.text:
                    self.log_result("Calculator Page Content", "PASS", "Calculator content detected")
                else:
                    self.log_result("Calculator Page Content", "WARN", "Calculator content not detected")
                    
        except Exception as e:
            self.log_result("Phase 3A Features", "FAIL", str(e))
    
    def generate_report(self):
        """Generate final test report"""
        total_tests = len(self.results)
        passed_tests = len([r for r in self.results if r["status"] == "PASS"])
        failed_tests = len([r for r in self.results if r["status"] == "FAIL"])
        warning_tests = len([r for r in self.results if r["status"] == "WARN"])
        
        print("\n" + "="*60)
        print("PHASE 3A DEPLOYMENT VERIFICATION REPORT")
        print("="*60)
        print(f"Total Tests: {total_tests}")
        print(f"✅ Passed: {passed_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"⚠️  Warnings: {warning_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests == 0:
            print("\n🎉 DEPLOYMENT VERIFICATION: SUCCESS")
            print("✅ All critical tests passed - Phase 3A is ready for user testing")
        elif failed_tests <= 2:
            print("\n⚠️ DEPLOYMENT VERIFICATION: MOSTLY SUCCESSFUL")
            print("✅ Core functionality working - Minor issues to address")
        else:
            print("\n❌ DEPLOYMENT VERIFICATION: ISSUES FOUND")
            print("❌ Multiple failures detected - Requires investigation")
        
        return {
            "total": total_tests,
            "passed": passed_tests,
            "failed": failed_tests,
            "warnings": warning_tests,
            "success_rate": (passed_tests/total_tests)*100
        }
    
    def run_all_tests(self):
        """Run complete verification suite"""
        print("🚀 Starting Phase 3A Deployment Verification...")
        print(f"Target URL: {self.base_url}")
        print("-" * 60)
        
        # Run tests in order
        connectivity_ok = self.test_basic_connectivity()
        if connectivity_ok:
            self.test_html_structure()
            self.test_asset_loading()
            accessible, total = self.test_page_accessibility()
            self.test_phase3a_features()
        
        # Generate final report
        return self.generate_report()

def main():
    # Phase 3A deployment URL
    url = "https://ty8490tyn073.space.minimax.io"
    
    verifier = Phase3AVerifier(url)
    results = verifier.run_all_tests()
    
    # Save results to file
    with open("/workspace/phase3a_verification_results.json", "w") as f:
        json.dump({
            "url": url,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "summary": results,
            "detailed_results": verifier.results
        }, f, indent=2)
    
    print(f"\n📋 Detailed results saved to: /workspace/phase3a_verification_results.json")

if __name__ == "__main__":
    main()