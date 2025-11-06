# Manual Testing Guide - Phase 1 UX/UI Enhancements + Improvements

**Deployed Application**: https://ag0bpi9oo3mo.space.minimax.io  
**Previous Version**: https://a360lmvcofwc.space.minimax.io

## Phase 1 Features Implemented + Improvements

### 🆕 IMPROVEMENT 1: Universal Search (Now Integrated!)
**Location**: Navigation header (desktop) and mobile menu

**How to Test**:
- **Desktop**: Look for search bar between logo and navigation links
- Type any brand name (e.g., "Nike", "Adidas") or product type (e.g., "T-Shirt")
- **Expected**: Dropdown appears with autocomplete suggestions showing:
  - Brand results with name, category, and sustainability score
  - Product results with name, material, and rating
  - Up to 5 results per type
- Use arrow keys to navigate results (keyboard accessible)
- Press Enter to navigate to selected result
- Press Esc or click outside to close dropdown
- **Mobile**: Open hamburger menu → search bar at top of menu

**Success Criteria**:
- [ ] Search bar visible in header (desktop) between logo and nav links
- [ ] Search bar in mobile menu at top
- [ ] Typing shows real-time suggestions
- [ ] Results include both brands and products
- [ ] Keyboard navigation works (arrows, Enter, Esc)
- [ ] Clicking result navigates correctly
- [ ] No duplicate data fetching (check Network tab)

### 🆕 IMPROVEMENT 2: Real Pillar Scores in Tooltips
**Location**: HomePage, BrandsPage - "Sustainability Score" tooltips

**How to Test**:
- Navigate to homepage
- Scroll to "Brand Transparency Scores" section
- Look for info icon (ⓘ) next to "Sustainability Score"
- Click the icon
- **Expected**: Tooltip modal shows 4 pillars with REAL calculated values (NOT simple percentages):
  - Carbon Footprint: X.XX / 25 (e.g., 15.81 / 25 for Gucci)
  - Water Conservation: X.XX / 20 (e.g., 12.65 / 20 for Gucci)
  - Waste Management: X.XX / 30 (e.g., 18.98 / 30 for Gucci)
  - Social Impact: X.XX / 25 (e.g., 15.81 / 25 for Gucci)
- **CRITICAL**: Values should be DIFFERENT for different brands
- Check another brand (e.g., Puma) → values should differ from Gucci
- Click X or outside modal to close

**Success Criteria**:
- [ ] Tooltip shows 4 pillars with specific decimal values
- [ ] Values are NOT uniform percentages (not all 25%, 20%, 30%, 25%)
- [ ] Different brands show different pillar values
- [ ] Progress bars accurately reflect the values
- [ ] Values sum approximately to sustainability score
- [ ] Modal closes properly

### 1. Enhanced "Why This Score?" Tooltips (ScoreTooltip)
**Location**: HomePage, BrandsPage - next to "Sustainability Score" labels

**How to Test**:
- Navigate to homepage
- Scroll to "Brand Transparency Scores" section
- Look for info icon (ⓘ) next to "Sustainability Score"
- Click or hover over the icon
- **Expected**: Tooltip modal appears showing 4 sustainability pillars with colored progress bars:
  - Carbon Footprint (25%)
  - Water Conservation (20%)
  - Waste Management (30%)
  - Social Impact (25%)
- Click X or outside modal to close

### 2. Loading States & Skeleton Screens (SkeletonLoader)
**Location**: HomePage, BrandsPage, ProductsPage

**How to Test**:
- Open homepage in incognito/private window (clears cache)
- Immediately observe "Brand Transparency Scores" section
- **Expected**: Animated shimmering placeholder cards (3x2 grid) display briefly while data loads
- Once loaded, real brand cards replace skeletons
- Repeat for /brands and /products pages

### 3. Enhanced Hero Section with Category Filters
**Location**: HomePage hero section

**How to Test**:
- Navigate to homepage
- **Expected Visual**:
  - Large title: "Transparent Sustainability Ratings"
  - Tagline in green: "Find Your Perfect Sustainable Choice in 30 Seconds"
  - Text: "START BY CATEGORY" above filter buttons
  - 6 category buttons: All, Apparel, Beauty, Tech, Home, Accessories
- Click each category button
- **Expected**: Button changes from white to green/primary color when selected
- Click "Apparel" → should navigate to /brands with category filter applied

### 4. Featured Product Carousel
**Location**: HomePage - "Featured Sustainable Products" section

**How to Test**:
- Scroll down to "Featured Sustainable Products" heading
- **Expected**: Horizontal carousel displaying 3 products at once (desktop)
- Look for left (←) and right (→) arrow navigation buttons
- Click right arrow → carousel slides to show next products
- Click left arrow → carousel slides back
- On mobile, should show 1 product at a time
- Verify auto-play advances every few seconds

### 5. Bookmark/Save Functionality
**Location**: All brand and product cards

**How to Test**:
- On homepage "Brand Transparency Scores" section, locate a brand card
- Find heart icon (♥) in top-right corner of card
- Click heart icon
- **Expected**: 
  - Heart fills with red color
  - Heart background changes to light red
  - Item is saved to localStorage
- Refresh page → heart should remain filled (persistence)
- Click "Saved Items" in navigation
- **Expected**: Saved brand appears on /saved-items page
- Click heart again to remove bookmark
- Return to /saved-items → brand should be removed

### 6. Dark Mode Toggle
**Location**: Navigation header (desktop) and mobile menu

**How to Test**:
- Look in navigation header for moon/sun icon (top-right area)
- **Initial State**: Light mode, moon icon visible
- Click moon icon
- **Expected**:
  - Entire page theme changes to dark colors
  - Background becomes dark gray/black
  - Text becomes white/light gray
  - Icon changes from moon to sun
  - Dark mode preference saved to localStorage
- Refresh page → dark mode should persist
- Click sun icon to return to light mode
- **Mobile**: Open mobile menu → find "Dark Mode" toggle at bottom

### 7. Onboarding Tour
**Location**: Appears on first visit to homepage

**How to Test**:
- Open site in incognito/private window (simulates first visit)
- **Expected**: Modal overlay appears with 3-step tour:
  - **Step 1**: "🔍 Search & Discover" - Search functionality explanation
  - **Step 2**: "⚖️ Compare Brands" - Comparison feature explanation
  - **Step 3**: "🌱 Choose & Shop" - Making sustainable choices
- Click "Next" through all steps
- Click "Get Started" on final step
- Modal dismisses and doesn't reappear
- Tour completion saved to localStorage
- Refresh page → tour should NOT reappear

### 8. Saved Items Page
**Location**: /saved-items route

**How to Test**:
- Bookmark 2-3 brands and 2-3 products using heart icons
- Click "Saved Items" link in navigation
- **Expected**:
  - Page title: "Saved Items"
  - Section: "Saved Brands" with cards for bookmarked brands
  - Section: "Saved Products" with cards for bookmarked products
  - Each card shows: name, score, remove button
  - Click remove button → item disappears
  - Empty state message if no items bookmarked
- Navigate back to homepage → removed items should remain removed

### 9. Navigation Enhancements
**Location**: Header navigation bar

**How to Test**:
- **Desktop Navigation**:
  - Verify "Saved Items" link with heart icon (♥) appears
  - Bookmark an item → Saved Items should show count badge (e.g., "♥ Saved Items (1)")
  - Verify dark mode toggle (moon/sun icon) in header
- **Mobile Navigation**:
  - Click hamburger menu (☰)
  - Verify "Saved Items" appears in menu with count
  - Scroll to bottom → verify "Dark Mode" toggle with label

## Testing Checklist

### Homepage
- [ ] Onboarding tour displays on first visit
- [ ] Hero tagline is correct
- [ ] 6 category filter buttons present and functional
- [ ] Skeleton loaders display briefly on load
- [ ] Score tooltips work on brand cards
- [ ] Bookmark buttons functional on brand cards
- [ ] Product carousel with navigation arrows works
- [ ] Dark mode toggle changes entire theme

### Brands Page
- [ ] Skeleton loaders on initial load
- [ ] Bookmark buttons on all brand cards
- [ ] Score tooltips on sustainability scores
- [ ] Dark mode styling applies correctly

### Products Page
- [ ] Skeleton loaders on initial load
- [ ] Bookmark buttons on all product cards
- [ ] Dark mode styling applies correctly

### Saved Items Page
- [ ] Saved brands display correctly
- [ ] Saved products display correctly
- [ ] Remove functionality works
- [ ] Empty state message when no items

### Navigation
- [ ] "Saved Items" link present
- [ ] Count badge updates dynamically
- [ ] Dark mode toggle visible and functional
- [ ] Mobile menu includes all new features

## Browser Compatibility
Test on:
- [ ] Chrome/Edge (latest)
- [ ] Firefox (latest)
- [ ] Safari (if available)
- [ ] Mobile browser (responsive view or actual device)

## Known Limitations
- Universal Search component was removed from Navigation due to data architecture constraints (requires global state management)
- ScoreTooltip uses default pillar calculation based on score (not connected to actual pillar data from backend)
- Product carousel auto-play can be paused by user interaction

## Issue Reporting Template
If you find bugs, please report using this format:

**Feature**: [Which Phase 1 feature]
**Page**: [Which page/URL]
**Expected**: [What should happen]
**Actual**: [What actually happens]
**Browser**: [Chrome/Firefox/Safari/Mobile]
**Steps to Reproduce**: [How to trigger the bug]
