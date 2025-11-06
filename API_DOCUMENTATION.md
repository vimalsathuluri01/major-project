# Sustainable Fashion Platform API Documentation

## Overview

The Sustainable Fashion Platform provides a comprehensive RESTful API and GraphQL endpoint for accessing sustainability data, brand information, product analytics, community features, and business intelligence. This documentation covers all available endpoints, authentication, rate limiting, and usage examples.

**Base URL**: `https://tgylsthpbpnldbaayhge.supabase.co`  
**API Version**: v1  
**Last Updated**: 2025-11-06

## Table of Contents

1. [Authentication](#authentication)
2. [RESTful API Endpoints](#restful-api-endpoints)
3. [GraphQL API](#graphql-api)
4. [Rate Limiting](#rate-limiting)
5. [Error Handling](#error-handling)
6. [Data Models](#data-models)
7. [Code Examples](#code-examples)
8. [API Client Libraries](#api-client-libraries)

## Authentication

### API Key Authentication
```bash
curl -H "apikey: your_api_key" \
     -H "Authorization: Bearer your_jwt_token" \
     https://tgylsthpbpnldbaayhge.supabase.co/rest/v1/brands
```

### JWT Authentication
For authenticated requests, include the user's JWT token:
```bash
curl -H "Authorization: Bearer your_jwt_token" \
     https://tgylsthpbpnldbaayhge.supabase.co/rest/v1/user_profiles
```

## RESTful API Endpoints

### Core Data Endpoints

#### Brands
- **GET** `/rest/v1/brands` - List all brands
- **GET** `/rest/v1/brands?id=eq.1` - Get brand by ID
- **GET** `/rest/v1/brands?category=eq.sportswear` - Filter by category
- **GET** `/rest/v1/brands?sustainability_score=gte.75` - Filter by score

**Query Parameters:**
- `select` - Specify columns to return
- `order` - Sort results
- `limit` - Limit number of results
- `offset` - Pagination offset

**Example Response:**
```json
{
  "id": 1,
  "name": "Patagonia",
  "category": "Outdoor",
  "sustainability_score": 87,
  "transparency_score_2024": 75,
  "carbon_footprint_mt": 1200,
  "water_usage_liters": 450000,
  "sustainability_rating": "Excellent"
}
```

#### Products
- **GET** `/rest/v1/fashion_products` - List all products
- **GET** `/rest/v1/fashion_products?id=eq.1` - Get product by ID
- **GET** `/rest/v1/fashion_products?product_type=eq.T-Shirt` - Filter by type
- **GET** `/rest/v1/fashion_products?sustainability_rating=eq.Excellent` - Filter by rating

#### Brand-Product Relationships
- **GET** `/rest/v1/brand_product_relationships` - Get all relationships
- **GET** `/rest/v1/brand_product_relationships?brand_id=eq.1` - Products by brand

### Community Features

#### Reviews & Ratings
- **GET** `/rest/v1/content_reviews` - List reviews
- **POST** `/rest/v1/content_reviews` - Create review
- **GET** `/rest/v1/review_votes` - Get review votes
- **POST** `/rest/v1/review_votes` - Vote on review

#### Forums
- **GET** `/rest/v1/forum_categories` - List forum categories
- **GET** `/rest/v1/forum_topics` - List forum topics
- **GET** `/rest/v1/forum_posts` - List forum posts
- **POST** `/rest/v1/forum_posts` - Create forum post

#### Social Features
- **GET** `/rest/v1/social_shares` - Get social sharing data
- **POST** `/rest/v1/social_shares` - Track social share
- **GET** `/rest/v1/hashtag_campaigns` - List hashtag campaigns

### Business Intelligence

#### Analytics
- **GET** `/rest/v1/user_activities` - User activity tracking
- **GET** `/rest/v1/social_proof_metrics` - Social proof data
- **GET** `/rest/v1/system_monitoring_metrics` - System metrics

#### E-commerce
- **GET** `/rest/v1/affiliate_partners` - List affiliate partners
- **GET** `/rest/v1/affiliate_clicks` - Click tracking data
- **GET** `/rest/v1/affiliate_conversions` - Conversion data

### User Management

#### Profiles
- **GET** `/rest/v1/user_profiles` - Get user profile (authenticated)
- **PATCH** `/rest/v1/user_profiles` - Update profile
- **GET** `/rest/v1/user_notifications` - Get notifications

#### Subscriptions
- **GET** `/rest/v1/sustain_subscriptions` - Get user subscriptions
- **POST** `/rest/v1/sustain_subscriptions` - Create subscription

## GraphQL API

### Endpoint
```
POST /graphql/v1
Content-Type: application/json
Authorization: Bearer your_jwt_token
```

### Schema Overview

```graphql
type Query {
  # Core Data
  brands(filter: BrandFilter, sort: [SortInput], limit: Int, offset: Int): [Brand]
  brand(id: ID!): Brand
  products(filter: ProductFilter, sort: [SortInput], limit: Int, offset: Int): [Product]
  product(id: ID!): Product
  
  # Advanced Queries
  brandComparison(brandIds: [ID!]!): BrandComparisonResult
  sustainabilityTrends(timeRange: TimeRange!): TrendData
  industryBenchmarks(category: String): BenchmarkData
  userDashboard: UserDashboardData
  
  # Analytics
  topPerformingBrands(category: String, limit: Int): [Brand]
  sustainabilityLeaderboard: [LeaderboardEntry]
  carbonFootprintAnalysis: CarbonAnalysis
  
  # Community
  forumDiscussions(categoryId: ID, limit: Int): [ForumTopic]
  userReviews(productId: ID, brandId: ID): [Review]
  socialMetrics: SocialMetricsData
}

type Mutation {
  # Reviews
  createReview(input: ReviewInput!): Review
  voteOnReview(reviewId: ID!, voteType: VoteType!): ReviewVote
  
  # Social
  shareContent(input: ShareInput!): SocialShare
  joinChallenge(challengeId: ID!): ChallengeParticipation
  
  # User Actions
  updateProfile(input: ProfileInput!): UserProfile
  trackActivity(input: ActivityInput!): UserActivity
}

type Brand {
  id: ID!
  name: String!
  category: String!
  sustainabilityScore: Float!
  transparencyScore: Float!
  carbonFootprint: Float!
  waterUsage: Float!
  wasteProduction: Float!
  sustainabilityRating: String!
  
  # Related data
  products: [Product!]!
  reviews: [Review!]!
  trendsData: TrendData
  benchmarkData: BenchmarkData
  
  # Pillar scores
  carbonPillarScore: Float
  waterPillarScore: Float
  wastePillarScore: Float
  socialPillarScore: Float
}

type BrandComparisonResult {
  brands: [Brand!]!
  metrics: ComparisonMetrics!
  recommendations: [String!]!
  differenceAnalysis: DifferenceAnalysis!
}

type TrendData {
  direction: String!
  percentage: Float!
  timeframe: String!
  historicalData: [TimeSeriesPoint!]!
}
```

### Example Queries

#### Complex Brand Comparison
```graphql
query CompareBrands($brandIds: [ID!]!) {
  brandComparison(brandIds: $brandIds) {
    brands {
      id
      name
      sustainabilityScore
      carbonFootprint
      waterUsage
      pillarScores {
        carbon
        water
        waste
        social
      }
    }
    metrics {
      averageScore
      bestPerformer
      improvementAreas
    }
    recommendations
  }
}
```

#### Sustainability Dashboard
```graphql
query UserDashboard {
  userDashboard {
    savedBrands {
      id
      name
      sustainabilityScore
      trend {
        direction
        percentage
      }
    }
    recommendedProducts {
      id
      productType
      sustainabilityRating
      carbonFootprint
    }
    impactMetrics {
      carbonSaved
      waterSaved
      sustainableChoices
    }
    challenges {
      id
      title
      progress
      reward
    }
  }
}
```

#### Industry Analytics
```graphql
query IndustryAnalytics($category: String!) {
  industryBenchmarks(category: $category) {
    averageScore
    topPerformers {
      name
      score
    }
    trends {
      timeframe
      improvement
    }
  }
  
  sustainabilityTrends(timeRange: LAST_YEAR) {
    categoryTrends {
      category
      improvement
      challenges
    }
    overallProgress
  }
}
```

## Rate Limiting

### Standard Limits
- **Free Tier**: 100 requests/hour
- **Basic Plan**: 1,000 requests/hour  
- **Professional Plan**: 10,000 requests/hour
- **Enterprise Plan**: Unlimited

### Headers
```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1699123456
```

### Rate Limit Exceeded Response
```json
{
  "error": "Rate limit exceeded",
  "code": "RATE_LIMIT_EXCEEDED",
  "message": "You have exceeded your hourly rate limit of 1000 requests",
  "reset_time": "2025-11-06T02:30:00Z"
}
```

## Error Handling

### Standard HTTP Status Codes
- `200` - Success
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `422` - Unprocessable Entity
- `429` - Rate Limit Exceeded
- `500` - Internal Server Error

### Error Response Format
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid sustainability score range",
    "details": {
      "field": "sustainability_score",
      "value": 150,
      "expected": "0-100"
    }
  }
}
```

## Data Models

### Core Models

#### Brand Model
```typescript
interface Brand {
  id: number;
  name: string;
  category: string;
  sustainability_score: number;
  transparency_score_2024: number;
  carbon_footprint_mt: number;
  water_usage_liters: number;
  waste_production_kg: number;
  sustainability_rating: string;
  country: string;
  created_at: string;
  
  // Pillar scores
  carbon_pillar_score?: number;
  water_pillar_score?: number;
  waste_pillar_score?: number;
  social_pillar_score?: number;
  
  // Trend data
  trend_direction?: string;
  trend_percentage?: number;
  industry_average_score?: number;
}
```

#### Product Model
```typescript
interface Product {
  id: number;
  product_type: string;
  material_type: string;
  carbon_footprint_kg_co2e_min: number;
  carbon_footprint_kg_co2e_max: number;
  carbon_footprint_kg_co2e_average: number;
  water_usage_liters: number;
  environmental_impact_score: number;
  sustainability_rating: string;
  manufacturing_complexity: string;
  expected_lifespan_years: number;
  created_at: string;
}
```

#### Review Model
```typescript
interface Review {
  id: number;
  user_id: string;
  content_type: string;
  content_id: number;
  rating: number;
  review_text: string;
  helpful_count: number;
  created_at: string;
}
```

## Code Examples

### JavaScript/TypeScript
```typescript
import { createClient } from '@supabase/supabase-js';

const supabase = createClient(
  'https://tgylsthpbpnldbaayhge.supabase.co',
  'your_anon_key'
);

// Fetch top sustainable brands
const { data: brands, error } = await supabase
  .from('brands')
  .select('*')
  .gte('sustainability_score', 75)
  .order('sustainability_score', { ascending: false })
  .limit(10);

// Create a review
const { data: review, error } = await supabase
  .from('content_reviews')
  .insert({
    content_type: 'brand',
    content_id: 1,
    rating: 5,
    review_text: 'Excellent sustainability practices!'
  });
```

### Python
```python
import httpx

headers = {
    'apikey': 'your_anon_key',
    'Authorization': 'Bearer your_jwt_token'
}

# Fetch brands
response = httpx.get(
    'https://tgylsthpbpnldbaayhge.supabase.co/rest/v1/brands',
    headers=headers,
    params={'sustainability_score': 'gte.75', 'limit': 10}
)
brands = response.json()

# GraphQL query
graphql_query = {
    'query': '''
        query TopBrands($limit: Int!) {
            brands(sort: [{field: "sustainability_score", direction: DESC}], limit: $limit) {
                id
                name
                sustainabilityScore
                category
            }
        }
    ''',
    'variables': {'limit': 10}
}

response = httpx.post(
    'https://tgylsthpbpnldbaayhge.supabase.co/graphql/v1',
    headers=headers,
    json=graphql_query
)
```

### cURL Examples
```bash
# Get top sustainable brands
curl -H "apikey: your_anon_key" \
     "https://tgylsthpbpnldbaayhge.supabase.co/rest/v1/brands?sustainability_score=gte.75&order=sustainability_score.desc&limit=10"

# Create a review
curl -X POST \
     -H "apikey: your_anon_key" \
     -H "Authorization: Bearer your_jwt_token" \
     -H "Content-Type: application/json" \
     -d '{"content_type":"brand","content_id":1,"rating":5,"review_text":"Great brand!"}' \
     "https://tgylsthpbpnldbaayhge.supabase.co/rest/v1/content_reviews"

# GraphQL query
curl -X POST \
     -H "apikey: your_anon_key" \
     -H "Content-Type: application/json" \
     -d '{"query":"query { brands(limit: 5) { id name sustainabilityScore } }"}' \
     "https://tgylsthpbpnldbaayhge.supabase.co/graphql/v1"
```

## API Client Libraries

### Official SDKs
- **JavaScript/TypeScript**: `@supabase/supabase-js`
- **Python**: `supabase-py`
- **Go**: `supabase-go`
- **Swift**: `supabase-swift`
- **Dart/Flutter**: `supabase-flutter`

### Community Libraries
- **Ruby**: `supabase-ruby`
- **PHP**: `supabase-php`
- **C#**: `supabase-csharp`

## API Versioning

The API uses URL-based versioning:
- Current: `/rest/v1/` and `/graphql/v1`
- Legacy: `/rest/v0/` (deprecated)

## Webhook Support

### Available Webhooks
- `brand.updated` - Brand data changes
- `review.created` - New review submitted
- `user.subscribed` - New subscription
- `challenge.completed` - User completes challenge

### Webhook Payload Example
```json
{
  "event": "brand.updated",
  "timestamp": "2025-11-06T01:30:00Z",
  "data": {
    "id": 1,
    "name": "Patagonia",
    "sustainability_score": 88,
    "previous_score": 87
  }
}
```

## Support

- **Documentation**: https://docs.sustainableratings.com
- **API Status**: https://status.sustainableratings.com
- **Support Email**: api-support@sustainableratings.com
- **Community Forum**: https://community.sustainableratings.com

---

*This documentation is automatically updated. Last generated: 2025-11-06 01:30:00 UTC*