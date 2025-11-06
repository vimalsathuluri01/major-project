# Manual Testing Guide
## Sustainability Dashboard - Final Verification

**Deployment URL:** https://sa3anmczrg9i.space.minimax.io

## Testing Status
Due to browser agent connectivity limitations in the sandbox environment, automated testing is unavailable. This guide provides comprehensive manual testing instructions to verify all implemented features.

---

## Test Checklist

### ✅ Test 1: Homepage Hero Section
**Navigation:** Open homepage (/)

**Verify:**
- [ ] Hero title displays: "Make Sustainable Fashion Choices with Confidence"
- [ ] Hero subtitle displays: "Compare brands, analyze sustainability metrics, and make informed decisions about your fashion purchases"
- [ ] Hero has gradient background (green to emerald)
- [ ] "Explore Brands" and "Compare Products" CTA buttons are present and styled correctly

**Expected Result:** Hero section is visually prominent with correct branding message.

---

### ✅ Test 2: Top Performing Brands Section
**Navigation:** Homepage (/) - scroll to "Top Performing Brands"

**Verify:**
- [ ] Section displays exactly 6 brand cards
- [ ] Top 3 brands show medal icons:
  - Rank #1: Gold medal (🥇 Trophy icon, yellow/amber color)
  - Rank #2: Silver medal (Award icon, gray color)
  - Rank #3: Bronze medal (Medal icon, orange/amber color)
- [ ] Each card shows:
  - Brand name
  - Sustainability score (large, colored number)
  - Score label (Poor/Below Average/Good/Excellent/Outstanding)
  - "View Details" button

**Expected Brands (in order):**
1. Gucci - Score: 63.26
2. Puma - Score: 59.56
3. Calvin Klein - Score: 58.52
4. Nike - Score: 57.78
5. Adidas - Score: 57.04
6. Ralph Lauren - Score: 56.30

**Expected Result:** Top 3 brands have distinct medal styling, all scores are prominently displayed in colored boxes.

---

### ✅ Test 3: Sustainability Score Display
**Navigation:** Brands page (/brands)

**Verify:**
- [ ] All brand cards show sustainability scores in colored boxes
- [ ] Color coding is correct:
  - Red (Poor): 0-25
  - Orange (Below Average): 26-50
  - Yellow-Green (Good): 51-75
  - Dark Green (Excellent): 76-90
  - Deep Green (Outstanding): 91-100
- [ ] Scores are displayed with 2 decimal places
- [ ] Score labels match the color bands

**Expected Result:** All 29 brands display prominent sustainability scores with appropriate color coding.

---

### ✅ Test 4: Tooltip Functionality
**Navigation:** Any page with metrics (Brands, Products, Brand Detail, Product Detail)

**Test Locations:**
1. Brands page - hover over "Sustainability Score"
2. Brands page - hover over "Transparency Score"
3. Product Detail page - hover over "Carbon Footprint"
4. Product Detail page - hover over "Water Usage"

**Verify:**
- [ ] Tooltip appears on hover with question mark icon
- [ ] Tooltip contains detailed explanation text
- [ ] Tooltip positioning is readable (not cut off)
- [ ] Tooltip disappears when mouse moves away

**Expected Tooltips:**
- **Sustainability Score:** "Our comprehensive sustainability rating (0-100) based on transparency, environmental metrics, and sustainable practices. Higher scores indicate better overall sustainability performance."
- **Transparency Score:** "Measures how openly a brand shares information about their supply chain, materials, and production processes. Higher transparency indicates better accountability."
- **Carbon Footprint:** "Total greenhouse gas emissions from production, measured in kg CO2 equivalent. Lower values indicate more climate-friendly products."
- **Water Usage:** "Total water consumption during production, measured in liters. Lower usage indicates better water efficiency."

**Expected Result:** All tooltips display correctly with comprehensive explanations.

---

### ✅ Test 5: Product-First Comparison Feature
**Navigation:** Compare page (/compare)

**Step-by-Step Test:**
1. **Step 1 - Product Type Selection:**
   - [ ] Page displays "Choose a Product Category" section
   - [ ] 11 product type cards are shown (T-Shirt, Jeans, Sneakers, Dress, Jacket, etc.)
   - [ ] Each card shows "X brands available"
   - [ ] Click on "T-Shirt" card (should show "19 brands available")

2. **Step 2 - Brand Selection:**
   - [ ] Page updates to show "Select Brands to Compare (2-4 brands)"
   - [ ] Only brands that manufacture T-Shirts are shown (19 brands)
   - [ ] Can select minimum 2, maximum 4 brands
   - [ ] Selected brands show checkmark and colored background
   - [ ] "Compare Selected Brands" button appears after selecting 2+ brands

3. **Step 3 - Comparison View:**
   - [ ] Click "Compare Selected Brands" button
   - [ ] Side-by-side comparison table appears
   - [ ] Each column shows one selected brand
   - [ ] Sustainability scores are prominently displayed at top
   - [ ] Key metrics are shown (Transparency, Carbon, Water, Materials, Waste)
   - [ ] All values are formatted correctly (units shown)

**Expected Result:** Product-first workflow works smoothly, users can select product type first, then choose brands for comparison.

---

### ✅ Test 6: Analytics Page - Industry Benchmarks & Leaderboard
**Navigation:** Analytics page (/analytics)

**Verify Industry Benchmarks Section:**
- [ ] Shows 4 metric cards:
  - Average Transparency Score
  - Average Carbon Efficiency
  - Average Water Efficiency
  - Average Sustainable Materials
- [ ] Each card shows industry average value
- [ ] Trend indicators are present (up/down arrows with percentages)

**Verify Top 10 Sustainability Leaders Section:**
- [ ] Shows exactly 10 brands in leaderboard
- [ ] Rank #1 has gold medal styling (yellow/amber background)
- [ ] Rank #2 has silver medal styling (gray background)
- [ ] Rank #3 has bronze medal styling (orange background)
- [ ] Each row shows: Rank, Brand Name, Sustainability Score, Score Bar
- [ ] Scores are in descending order

**Expected Top 3:**
1. Gucci - 63.26
2. Puma - 59.56
3. Calvin Klein - 58.52

**Expected Result:** Analytics page provides clear industry overview with visually distinct top performers.

---

### ✅ Test 7: Product Detail Page - Lifecycle Assessment
**Navigation:** Products page (/products) → Click any product card

**Verify Lifecycle Assessment Section:**
- [ ] Section title: "Lifecycle Environmental Impact"
- [ ] Shows 4 lifecycle phases as bar chart:
  - Production (largest impact)
  - Transportation
  - Use Phase
  - End of Life
- [ ] Chart shows both Carbon (kg CO2e) and Water (L) impact
- [ ] Bars are color-coded (blue for carbon, green for water)
- [ ] Percentages or values are visible

**Verify Environmental Impact Profile:**
- [ ] Radar chart shows 5 dimensions:
  - Carbon Footprint
  - Water Usage
  - Waste Generation
  - Material Sustainability
  - Manufacturing Complexity
- [ ] Chart area is filled with green color
- [ ] Scale is normalized (0-100)

**Verify Manufacturing Complexity:**
- [ ] Shows complexity score (0-10)
- [ ] Color-coded indicator (green = low, yellow = medium, red = high)
- [ ] Brief explanation of what the score means

**Expected Result:** Product detail page provides comprehensive lifecycle and environmental analysis with visualizations.

---

### ✅ Test 8: Navigation Branding
**Navigation:** Any page

**Verify:**
- [ ] Site name in navigation bar: "Transparent Sustainability Ratings"
- [ ] Navigation links include: "Home" (not "Dashboard"), "Brands", "Products", "Compare", "Analytics"
- [ ] Logo/branding uses Leaf icon
- [ ] Navigation is sticky/fixed at top

**Expected Result:** Consistent branding throughout the site with updated naming.

---

### ✅ Test 9: Waste Production Time Period Display
**Navigation:** Brands page (/brands) → Any brand card

**Verify:**
- [ ] Waste production shows value AND time period
- [ ] Format: "XXX kg/annually" or "XXX tons/year"
- [ ] Time period is clearly visible, not truncated

**Test Additional Locations:**
- [ ] Brand Detail page - waste metric shows time period
- [ ] Compare page - waste column shows time period

**Expected Result:** All waste metrics include time period for clarity (no ambiguous "450 kg" without timeframe).

---

### ✅ Test 10: Responsive Design
**Test on Multiple Screen Sizes:**

**Desktop (1920x1080):**
- [ ] Navigation is horizontal
- [ ] Brand cards show in grid (3-4 columns)
- [ ] Charts and visualizations are full-width and readable
- [ ] No horizontal scrolling required

**Tablet (768x1024):**
- [ ] Navigation remains usable (may collapse to hamburger)
- [ ] Brand cards show in 2 columns
- [ ] Charts resize appropriately
- [ ] Touch targets are large enough

**Mobile (375x667):**
- [ ] Navigation collapses to hamburger menu
- [ ] Brand cards stack in single column
- [ ] All text is readable (min 16px font size)
- [ ] Buttons and links are touch-friendly (min 44px height)
- [ ] No content is cut off or requires horizontal scrolling

**Expected Result:** Application is fully responsive and usable on all device sizes.

---

## Additional Verification Points

### Data Accuracy
- [ ] All 29 brands are displayed
- [ ] Sustainability scores range from 0-100
- [ ] No placeholder text remains (e.g., "Lorem ipsum", "Coming soon")
- [ ] All metrics have proper units (kg, L, %, etc.)

### UI/UX Quality
- [ ] Color scheme is consistent (green/emerald theme)
- [ ] Font sizes are readable (body text ≥16px)
- [ ] Loading states are handled gracefully
- [ ] Error states show helpful messages
- [ ] Interactive elements have hover states
- [ ] Links and buttons are clearly distinguishable

### Performance
- [ ] Page loads within 3 seconds on normal connection
- [ ] No console errors in browser DevTools
- [ ] Images load without broken links
- [ ] Smooth scrolling and transitions

---

## Issue Reporting Template

If you encounter any issues during testing, please report using this format:

```
**Issue #X: [Brief Description]**
- Page: [Page name/URL]
- Feature: [Which feature from test checklist]
- Expected: [What should happen]
- Actual: [What actually happens]
- Severity: [Critical/High/Medium/Low]
- Screenshots: [If applicable]
```

---

## Testing Complete - Report Format

After completing all tests, please provide:

1. **Overall Status:** ✅ All tests passed / ⚠️ Minor issues found / ❌ Major issues found
2. **Test Results:** X/10 tests passed
3. **Issues Found:** List any issues using template above
4. **Browser Tested:** Chrome/Firefox/Safari version
5. **Device Tested:** Desktop/Tablet/Mobile specs
6. **Recommendation:** Ready for production / Needs fixes

---

## Quick Reference: All Implemented Features

✅ Complete rebranding to "Transparent Sustainability Ratings"
✅ Formula-based sustainability scoring (0-100) for all 29 brands
✅ Homepage redesign with Top Performing Brands (medals for top 3)
✅ Featured Products section on homepage
✅ Product-first comparison workflow (select product → select brands)
✅ Comprehensive tooltip system for all metrics
✅ Enhanced analytics with Industry Benchmarks and Top 10 Leaderboard
✅ Lifecycle assessment breakdown on product detail pages
✅ Environmental impact radar charts
✅ Waste production with time period display
✅ Data source indicators throughout
✅ Color-coded sustainability ratings (Poor/Below Average/Good/Excellent/Outstanding)
✅ Responsive design for mobile/tablet/desktop

---

**Documentation Date:** 2025-11-05
**Deployment URL:** https://sa3anmczrg9i.space.minimax.io
**Testing Status:** Awaiting manual verification
