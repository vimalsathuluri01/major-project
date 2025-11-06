# Manual Backend Setup Instructions

## Current Status
- ✅ Frontend: Fully deployed at https://7785d0byhs60.space.minimax.io
- ⏳ Backend: Blocked by expired Supabase access token

## Problem
All Supabase operations (migrations, edge functions, data loading) require a refreshed access token. The following tools are blocked:
- `apply_migration`
- `execute_sql`
- `batch_deploy_edge_functions`
- `test_edge_function`

## Manual Solution Options

### Option 1: Use Supabase Dashboard (Recommended)

1. **Create Tables** via SQL Editor in Supabase Dashboard:
   - Navigate to: https://supabase.com/dashboard/project/ikwydcaspwnkpllhmjdy/sql
   - Run the SQL from: `/workspace/supabase/migrations/20251105_create_brands_products_tables.sql`

2. **Load Data** via Table Editor or SQL:
   - Option A: Use the Supabase Dashboard Table Editor to import CSV files
   - Option B: Run the Python script after setting environment variables:
     ```bash
     export SUPABASE_URL="https://ikwydcaspwnkpllhmjdy.supabase.co"
     export SUPABASE_SERVICE_ROLE_KEY="<your_service_role_key>"
     python3 /workspace/code/load_brands_products_to_supabase.py
     ```

### Option 2: Deploy Edge Function for Data Loading

If you have Supabase CLI access with valid credentials:

```bash
cd /workspace
supabase functions deploy init-database

# Then call the function with data:
curl -X POST https://ikwydcaspwnkpllhmjdy.supabase.co/functions/v1/init-database \
  -H "Authorization: Bearer <anon_key>" \
  -H "Content-Type: application/json" \
  -d @complete_data_payload.json
```

### Option 3: Refresh Token and Continue

Request the coordinator to call `ask_for_refresh_supabase_auth_token`, then the automated scripts can proceed:
1. Run `/workspace/supabase/migrations/20251105_create_brands_products_tables.sql`
2. Execute `/workspace/code/load_brands_products_to_supabase.py`

## Data Files Ready

All data has been prepared:
- **Brands CSV**: `/workspace/data/major_fashion_brands_sustainability_data.csv` (29 brands)
- **Products CSV**: `/workspace/data/fashion_products_sustainability_data.csv` (60 products)
- **Migration SQL**: `/workspace/supabase/migrations/20251105_create_brands_products_tables.sql`
- **Python Loader**: `/workspace/code/load_brands_products_to_supabase.py`
- **Edge Function**: `/workspace/supabase/functions/init-database/index.ts`

## Expected Result

Once backend is set up:
1. Tables created: `brands` (29 records) and `fashion_products` (60 records)
2. Frontend will display real data on all pages
3. Search and filter functionality will work with real data
4. Brand comparison will show actual sustainability metrics

## Verification Steps

After data is loaded, verify at https://7785d0byhs60.space.minimax.io:
1. Home page shows 29 brands count
2. Brands page displays all fashion brands with filters working
3. Products page shows 60+ product types
4. Each brand/product card shows real sustainability metrics
