# Phase 3 Implementation Plan
## Business & Monetization Features

**Start Date**: 2025-11-05 22:52  
**Current Platform**: https://nuee4o7wtp4l.space.minimax.io (Phase 2 Complete)

---

## Scope Assessment

This is a **production-grade commercial SaaS platform** implementation requiring:
- 10 major feature categories
- Full authentication system
- Payment processing infrastructure
- Multiple revenue streams
- Enterprise-grade security
- Comprehensive analytics

**Realistic Timeline**: 2-3 weeks for full production implementation

**This Session Focus**: Foundation + Core Business Features (Phase 3A)

---

## Phase 3A - Foundation & Core Business (This Session)

### 1. Database Schema Design
**Priority**: CRITICAL - Foundation for all features

**New Tables**:
```sql
-- User Authentication & Profiles
CREATE TABLE user_profiles (
  id UUID PRIMARY KEY REFERENCES auth.users(id),
  email TEXT UNIQUE NOT NULL,
  full_name TEXT,
  company_name TEXT,
  role TEXT, -- 'consumer' | 'developer' | 'enterprise'
  subscription_tier TEXT DEFAULT 'free', -- 'free' | 'pro' | 'enterprise'
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- API Keys for Developer Access
CREATE TABLE api_keys (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES user_profiles(id),
  key_hash TEXT NOT NULL,
  key_prefix TEXT NOT NULL,
  name TEXT,
  usage_limit INTEGER DEFAULT 1000,
  usage_count INTEGER DEFAULT 0,
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  expires_at TIMESTAMPTZ
);

-- Subscription Management
CREATE TABLE subscriptions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES user_profiles(id),
  stripe_subscription_id TEXT UNIQUE,
  tier TEXT NOT NULL, -- 'pro' | 'enterprise'
  status TEXT DEFAULT 'active', -- 'active' | 'canceled' | 'past_due'
  current_period_start TIMESTAMPTZ,
  current_period_end TIMESTAMPTZ,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Carbon Footprint Tracking
CREATE TABLE carbon_footprints (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES user_profiles(id),
  wardrobe_size INTEGER,
  shopping_frequency TEXT,
  yearly_estimate_kg DECIMAL,
  calculation_date TIMESTAMPTZ DEFAULT NOW()
);

-- Carbon Offsets
CREATE TABLE carbon_offsets (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES user_profiles(id),
  product_id UUID REFERENCES products(id),
  offset_amount_kg DECIMAL,
  offset_provider TEXT,
  cost DECIMAL,
  certificate_url TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Generated Reports
CREATE TABLE generated_reports (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES user_profiles(id),
  report_type TEXT, -- 'sustainability' | 'footprint' | 'comparison'
  metrics JSON,
  file_url TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Contact Inquiries (B2B/Enterprise)
CREATE TABLE contact_inquiries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email TEXT NOT NULL,
  company_name TEXT,
  inquiry_type TEXT, -- 'enterprise' | 'api' | 'partnership'
  message TEXT,
  status TEXT DEFAULT 'new', -- 'new' | 'contacted' | 'converted'
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- User Saved Items (Bookmarks already in frontend, sync to DB)
CREATE TABLE user_bookmarks (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES user_profiles(id),
  item_type TEXT, -- 'brand' | 'product'
  item_id UUID,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  UNIQUE(user_id, item_type, item_id)
);
```

**RLS Policies**: Enable Row Level Security for all tables

### 2. User Authentication System
**Components**:
- AuthContext (React Context for auth state)
- Login page (/login)
- Signup page (/signup)
- Auth callback handler (/auth/callback)
- Protected routes wrapper
- User profile page (/profile)
- Password reset flow

**Features**:
- Email/password authentication
- Email verification
- Session management
- Protected route guards
- User profile management

### 3. New Pages - Business & Tools

**A. B2B Enterprise Page (/business)**
- Hero section: "Enterprise Sustainability Solutions"
- Value propositions: ESG compliance, supply chain risk, regulatory reporting
- Feature comparison table (Basic/Pro/Enterprise)
- Pricing tiers (hide exact pricing, "Contact Sales")
- Contact form for enterprise inquiries
- Case study carousel (3-4 examples)
- Integration showcase (API, webhooks, data exports)

**B. Developer API Playground (/api)**
- Interactive API documentation
- Live code examples (JavaScript, Python, cURL)
- Sample endpoints:
  - GET /api/brands/{id}/score
  - GET /api/products/{id}/sustainability
  - GET /api/search?query=
- Authentication guide (API key setup)
- Rate limiting information
- API key signup form (generates keys in database)
- Pricing: Free tier (1,000 requests/month), Pro ($49/month, 10,000 requests)

**C. Carbon Footprint Calculator (/calculator)**
- Interactive multi-step form:
  - Step 1: Wardrobe size (# of items)
  - Step 2: Shopping frequency (weekly/monthly/quarterly)
  - Step 3: Product categories breakdown
- Real-time calculation display
- Results page with:
  - Yearly CO2 estimate (kg)
  - Comparison to averages
  - Personalized swap suggestions
  - Offset options
- Save results (requires login)
- Progress tracking chart (if returning user)

**D. Custom Report Generator (/reports)**
- Report builder interface:
  - Select brands/products
  - Choose metrics (carbon, water, waste, social)
  - Select chart types
  - Customize branding (logo, colors)
- Generate PDF button (using jsPDF library)
- Download options (PDF, CSV)
- Report history (requires login)
- Share report functionality

**E. Mobile App Teaser (Homepage Section)**
- "Coming Soon" section on homepage
- App feature preview cards
- QR code for newsletter signup
- Email capture for app launch notification
- App store placeholder buttons (non-functional)

### 4. Premium Features Structure

**Free Tier**:
- Browse brands and products
- View sustainability scores
- Basic comparisons (2-3 items)
- Carbon footprint calculator (limited)
- 3 report generations per month

**Pro Tier** ($19/month):
- Unlimited comparisons
- Advanced filtering
- Unlimited report generation
- API access (10,000 requests/month)
- Priority support
- Early access to new features

**Enterprise Tier** (Custom pricing):
- Custom API limits
- Dedicated account manager
- White-label options
- Custom integrations
- SLA guarantees
- Bulk data exports

**Implementation**:
- Feature gating components
- Subscription check middleware
- Upgrade prompts throughout app
- Subscription management page (/subscription)

### 5. Frontend Enhancements

**New Components**:
- PricingCard.tsx (display pricing tiers)
- ContactForm.tsx (B2B inquiries)
- CodeBlock.tsx (API documentation)
- ReportBuilder.tsx (report customization)
- CalculatorForm.tsx (carbon calculator)
- UpgradeModal.tsx (prompt for premium)
- FeatureGate.tsx (lock premium features)

**Updated Components**:
- Navigation: Add Login/Signup buttons, user menu
- HomePage: Add mobile app teaser section
- ProductDetailPage: Add "Buy Now" button structure
- BrandDetailPage: Add enterprise contact CTA

---

## Phase 3B - Full Implementation (Future Session Required)

### Payment Processing (Stripe)
- Full Stripe integration
- Checkout flow
- Subscription management
- Webhook handling
- Invoice generation

### API Backend
- Actual API endpoints with Express/Edge Functions
- Rate limiting middleware
- API key validation
- Usage tracking
- Webhook delivery system

### Affiliate System
- Partner dashboard
- Commission tracking
- Link generation
- Conversion analytics
- Payout management

### Advanced Features
- Real carbon offset API integration
- Advanced analytics dashboard
- Email automation (SendGrid/Mailgun)
- A/B testing infrastructure
- Performance monitoring

---

## Implementation Order (This Session)

1. **Database Tables** (30 min)
   - Create all table schemas
   - Set up RLS policies
   - Test table creation

2. **Authentication System** (45 min)
   - AuthContext implementation
   - Login/Signup pages
   - Protected routes
   - Profile page

3. **B2B Enterprise Page** (30 min)
   - Hero section
   - Features & pricing
   - Contact form

4. **API Playground Page** (30 min)
   - Documentation
   - Code examples
   - API key signup form

5. **Carbon Calculator** (30 min)
   - Multi-step form
   - Calculation logic
   - Results display

6. **Report Generator** (30 min)
   - Builder interface
   - PDF generation (jsPDF)
   - Download functionality

7. **Mobile App Teaser** (15 min)
   - Homepage section
   - Newsletter signup

8. **Premium Feature Structure** (30 min)
   - Feature gating
   - Subscription page
   - Upgrade prompts

9. **Testing & Deployment** (30 min)
   - Build & test
   - Deploy to production
   - Verify all features

**Total Estimated Time**: 4-5 hours

---

## Success Criteria

**Must Have** (Phase 3A):
- User authentication working
- All new pages created and functional
- Database schema complete
- Calculator and report generator working
- B2B page with contact form
- API playground with documentation
- Feature gating implemented
- All existing features maintained

**Nice to Have** (Document for Phase 3B):
- Stripe integration guide
- API backend implementation plan
- Affiliate system architecture
- Email automation setup guide

---

## Technical Stack

**Frontend**:
- React + TypeScript
- TailwindCSS
- jsPDF (report generation)
- QRCode.react (QR codes)
- React Hook Form (forms)

**Backend**:
- Supabase Auth
- Supabase Database (PostgreSQL)
- Edge Functions (for future API)

**Future Integrations**:
- Stripe (payments)
- SendGrid/Mailgun (emails)
- Carbon offset APIs
- Analytics platforms

---

## Risk Mitigation

**Scope Risk**: Phase 3 is massive - focusing on foundation and core features first
**Timeline Risk**: Clear separation between Phase 3A (this session) and Phase 3B (future)
**Technical Risk**: Using proven libraries and Supabase features
**Security Risk**: Following Supabase auth best practices, RLS policies enabled

---

## Next Steps After This Session

1. Review Phase 3A implementation
2. Test all new features thoroughly
3. Plan Phase 3B implementation timeline
4. Gather Stripe API keys for payment integration
5. Research carbon offset API providers
6. Design email templates for automation
7. Set up analytics tracking

---

**Let's build the commercial foundation!**
