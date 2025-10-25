from supabase import create_client
from supabase_config import SUPABASE_URL, SUPABASE_KEY

print("Testing Supabase connection...")

try:
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
    print("✅ Connected to Supabase")
    
    # Test insert
    print("\nTesting insert...")
    data = {
        "speaker_id": "Test_Speaker",
        "confidence": 0.95,
        "text": "This is a test message"
    }
    
    result = supabase.table("conversations").insert(data).execute()
    print(f"✅ Test record inserted: {result.data}")
    
    # Test query
    print("\nTesting query...")
    result = supabase.table("conversations").select("*").limit(5).execute()
    print(f"✅ Retrieved {len(result.data)} records:")
    for record in result.data:
        print(f"  - [{record['speaker_id']}] {record['text'][:50]}...")
    
    print("\n✅ All tests passed!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
