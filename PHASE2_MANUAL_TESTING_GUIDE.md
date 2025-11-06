# Phase 2 Manual Testing Guide

**Deployed URL**: https://hkay9r86461c.space.minimax.io  
**Test Date**: 2025-11-05  
**Status**: Manual Testing Required (Automated tools unavailable)

---

## Testing Checklist

### ✅ Feature 1: Trend Indicators

**Location**: HomePage, BrandsPage, BrandDetailPage

**How to Test**:
1. **HomePage**:
   - Navigate to homepage
   - Scroll to "Brand Transparency Scores" section
   - Look for small colored indicators in the TOP-LEFT corner of each brand card
   - **Expected**: Green up arrow (↑) with percentage for "improving" trends
   - **Expected**: Red down arrow (↓) with percentage for "declining" trends
   - **Expected**: Blue horizontal line (→) with percentage for "stable" trends
   - Hover over indicators to see tooltip explanations

2. **BrandsPage**:
   - Click "Brands" in navigation
   - Check TOP-LEFT corner of each brand card for trend indicators
   - Verify arrows and percentages are visible

3. **BrandDetailPage**:
   - Click any brand from BrandsPage
   - After "Back to Brands" link, look for trend indicator near the top
   - Verify it shows direction and percentage

**Pass Criteria**: ✓ Trend indicators visible with correct colors and icons  
**Fail Criteria**: ✗ No indicators, wrong colors, or missing percentages

---

### ✅ Feature 2: Enhanced Transparency Scores

**Location**: All brand cards

**How to Test**:
1. On any page showing brands, look for transparency badges
2. **Expected badges**: "Excellent Transparency" (green), "Moderate Transparency" (yellow), or "Low Transparency" (red)
3. Verify badges appear alongside sustainability ratings

**Pass Criteria**: ✓ Color-coded transparency badges visible  
**Fail Criteria**: ✗ No badges or incorrect tier labels

---

### ✅ Feature 3: Industry Comparison Toggle

**Location**: HomePage "Industry Performance Analysis" section, BrandDetailPage

**How to Test**:

**On HomePage**:
1. Scroll to "Industry Performance Analysis" section (after "Featured Sustainable Products")
2. Look for a toggle button labeled "Compare with Industry Average"
3. Click the toggle ON
4. **Expected**: A bar chart should appear showing:
   - Two bars: "This Brand" vs "Industry Average"
   - Color coding: Green if brand is above average, Red if below
   - Percentage difference displayed
5. Click toggle OFF - chart should disappear

**On BrandDetailPage**:
1. Navigate to any brand detail page
2. Scroll to "Industry Performance Comparison" section
3. Test the same toggle functionality
4. Verify chart shows brand vs category average

**Pass Criteria**: ✓ Toggle works, chart appears/disappears, correct data displayed  
**Fail Criteria**: ✗ Toggle doesn't work, chart missing, or incorrect data

---

### ✅ Feature 4: Alternative Brand Suggestions

**Location**: HomePage "Discover Sustainable Alternatives" section

**How to Test**:
1. Scroll to "Discover Sustainable Alternatives" section
2. **Expected filters**:
   - Category buttons: All, Sportswear, Fast Fashion, Luxury, Denim, etc.
   - Price filters: All, Budget (<$50), Mid-range ($50-$150), Premium (>$150)
3. Click different category filters - brand cards should update
4. Click different price filters - recommendations should change
5. Verify each brand card shows:
   - Brand name and category
   - Sustainability score (large number, color-coded)
   - "View Details" link
6. Verify brands are sorted by sustainability score (highest first)

**Pass Criteria**: ✓ Filters work, brands update correctly, scores visible  
**Fail Criteria**: ✗ Filters don't work, brands don't change, or no scores

---

### ✅ Feature 5: Interactive Lifecycle Charts

**Location**: ProductDetailPage "Lifecycle Assessment" section

**How to Test**:
1. Click "Products" in navigation
2. Click any product (e.g., first T-Shirt)
3. Scroll to "Lifecycle Assessment" section
4. **Expected components**:
   - Toggle buttons: "Carbon" and "Water"
   - Pie chart showing percentage distribution by lifecycle stage
   - Bar chart showing absolute values for carbon and water
5. Click "Carbon" toggle - pie chart should show carbon distribution
6. Click "Water" toggle - pie chart should show water distribution
7. Hover over chart segments for tooltips with details
8. Verify 5 lifecycle stages shown:
   - Raw Materials (25% carbon, 40% water)
   - Manufacturing (30% carbon, 30% water)
   - Transportation (10% carbon, 5% water)
   - Consumer Use (25% carbon, 20% water)
   - End-of-Life (10% carbon, 5% water)

**Pass Criteria**: ✓ Both charts visible, toggle works, correct data  
**Fail Criteria**: ✗ Charts missing, toggle broken, or incorrect percentages

---

### ✅ Feature 6: Supply Chain Map

**Location**: ProductDetailPage "Supply Chain Journey" section

**How to Test**:
1. On same ProductDetailPage, scroll to "Supply Chain Journey" section
2. **Expected**: 5 clickable stage buttons in a horizontal row:
   - Raw Materials (Package icon)
   - Manufacturing (Factory icon)
   - Distribution (Truck icon)
   - Consumer Use (Shopping Bag icon)
   - End-of-Life (Recycle icon)
3. Each stage should show carbon % and water % below icon
4. Click on "Raw Materials" stage
5. **Expected**: Detailed panel appears below showing:
   - Stage description
   - Environmental impact boxes (Carbon Impact %, Water Impact %)
   - Key Processes list
   - Sustainability Practices with status badges (Good/Moderate/Poor)
6. Click other stages and verify details appear
7. Click same stage again - panel should close

**Pass Criteria**: ✓ All 5 stages clickable, details appear correctly  
**Fail Criteria**: ✗ Stages not clickable, details missing, or incorrect data

---

### ✅ Feature 7: Enhanced Methodology Page

**Location**: Footer link "Methodology"

**How to Test**:

**Accordion Sections**:
1. Click "Methodology" link in footer
2. **Expected**: 4 accordion sections:
   - Sustainability Scoring Methodology
   - Data Sources & Verification
   - Key Sustainability Metrics Explained
   - Recognized Certifications
3. Click each section header to expand
4. Verify detailed content appears with proper formatting
5. Click again to collapse

**Interactive Quiz**:
1. Scroll to "Test Your Knowledge" section
2. **Expected**: 3 quiz questions with 4 options each:
   - Q1: "What are Scope 3 emissions?"
   - Q2: "What does GOTS certification guarantee?"
   - Q3: "Why is transparency score important?"
3. Select one answer for each question
4. Click "Submit Answers" button
5. **Expected**: Score appears (e.g., "Your Score: 2/3")
6. **Expected**: Explanations appear in blue boxes below each question
7. Click "Retake Quiz" - selections should clear

**FAQ Section**:
1. Scroll to "Frequently Asked Questions"
2. Verify 5 FAQ cards are displayed with questions and answers
3. Check readability and formatting

**Pass Criteria**: ✓ Accordion works, quiz functional with scoring, FAQ visible  
**Fail Criteria**: ✗ Accordion broken, quiz doesn't submit, or FAQ missing

---

### ✅ Feature 8: Shareable Infographics

**Location**: BrandDetailPage "Share This Report" section

**How to Test**:
1. Navigate to any brand detail page
2. Scroll to "Share This Report" section
3. **Expected**: Infographic preview showing:
   - Brand name and category
   - Large sustainability score with color-coded label
   - Key metrics grid (4 boxes): Carbon Footprint, Water Usage, Sustainable Materials, Transparency
   - Performance bars showing percentages
   - Footer with "Transparent Sustainability Ratings" and date
4. **Action buttons** above infographic:
   - "Download Report" (green button with download icon)
   - "Email" (gray button with mail icon)
   - "Copy Link" (gray button with copy icon)

**Test Actions**:
1. Click "Download Report"
   - **Expected**: PNG image file downloads to your computer
   - Verify downloaded image contains the infographic
2. Click "Email"
   - **Expected**: Default email client opens with pre-filled subject and body
3. Click "Copy Link"
   - **Expected**: Button text changes to "Copied!" briefly
   - Paste in browser to verify current page URL was copied

**Pass Criteria**: ✓ Infographic renders, all 3 buttons work correctly  
**Fail Criteria**: ✗ Infographic missing, download fails, buttons don't work

---

### ✅ Feature 9: Responsive Design

**How to Test**:
1. Open browser DevTools (F12)
2. Toggle device toolbar (Ctrl+Shift+M or Cmd+Shift+M)
3. Select "iPhone SE" or set width to 375px
4. Navigate through all pages and verify:
   - Trend indicators still visible on mobile
   - Charts resize properly
   - Toggle buttons accessible
   - Filters stack vertically
   - Supply chain stages remain clickable
   - Methodology accordion works on mobile
   - Infographic preview scales down

**Pass Criteria**: ✓ All Phase 2 features usable on mobile viewport  
**Fail Criteria**: ✗ Features broken, overlapping, or inaccessible on mobile

---

## Quick Verification Checklist

Use this for rapid validation:

- [ ] **HomePage**: Trend indicators visible on brand cards
- [ ] **HomePage**: Industry comparison toggle creates chart
- [ ] **HomePage**: Alternative suggestions filter and display brands
- [ ] **BrandsPage**: Trend indicators + "vs Industry Avg" metrics visible
- [ ] **BrandDetailPage**: Trend indicator at top, industry comparison section, shareable infographic
- [ ] **ProductDetailPage**: Supply chain map with 5 clickable stages
- [ ] **ProductDetailPage**: Lifecycle charts with Carbon/Water toggle
- [ ] **MethodologyPage**: Accordion sections, interactive quiz, FAQ
- [ ] **Mobile**: All features work on 375px width

---

## Issue Reporting Template

If you find bugs, please report using this format:

```
**Feature**: [Feature name]
**Page**: [URL or page name]
**Issue**: [Description of what's wrong]
**Expected**: [What should happen]
**Actual**: [What actually happens]
**Screenshot**: [Optional]
```

---

## Testing Status

**Last Updated**: 2025-11-05 22:26  
**Tester**: [Your name]  
**Results**: [Update after testing]

### Feature Status
- [ ] Feature 1: Trend Indicators - PENDING
- [ ] Feature 2: Transparency Scores - PENDING
- [ ] Feature 3: Industry Comparison - PENDING
- [ ] Feature 4: Alternative Suggestions - PENDING
- [ ] Feature 5: Lifecycle Charts - PENDING
- [ ] Feature 6: Supply Chain Map - PENDING
- [ ] Feature 7: Methodology Page - PENDING
- [ ] Feature 8: Shareable Infographics - PENDING
- [ ] Feature 9: Responsive Design - PENDING

**Overall Status**: AWAITING MANUAL TESTING
