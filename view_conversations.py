from supabase import create_client
from supabase_config import SUPABASE_URL, SUPABASE_KEY
from datetime import datetime

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

print("="*60)
print("STORED CONVERSATIONS")
print("="*60)

try:
    # Get all conversations ordered by timestamp
    result = supabase.table("conversations")\
        .select("*")\
        .order("timestamp", desc=True)\
        .limit(50)\
        .execute()
    
    if result.data:
        print(f"\nTotal conversations: {len(result.data)}\n")
        
        for conv in result.data:
            timestamp = conv.get('timestamp', 'N/A')
            speaker = conv.get('speaker_id', 'Unknown')
            confidence = conv.get('confidence', 0)
            text = conv.get('text', '')
            
            print(f"[{timestamp}]")
            print(f"Speaker: {speaker} (confidence: {confidence:.2f})")
            print(f"Text: {text}")
            print("-" * 60)
    else:
        print("\nNo conversations found in database.")
        
except Exception as e:
    print(f"❌ Error: {e}")
