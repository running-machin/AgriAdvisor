"""
Test script to verify Google AI API integration
Run this to test if your Google AI API key is working correctly
"""

import os
import sys
from dotenv import load_dotenv

# Add src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

def test_google_ai():
    """Test Google AI API connectivity"""
    
    # Load environment variables
    load_dotenv()
    
    # Check if API key exists
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("❌ Error: GOOGLE_API_KEY not found in environment variables")
        print("Please check your .env file")
        return False
    
    try:
        # Import and test Google AI
        from langchain_google_genai import ChatGoogleGenerativeAI
        
        print("🧪 Testing Google AI API connection...")
        
        # Initialize the model
        llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            temperature=0.1,
            google_api_key=api_key
        )
        
        # Test with a simple query
        test_prompt = "What are the basic requirements for growing wheat?"
        print(f"📝 Sending test prompt: '{test_prompt}'")
        
        response = llm.invoke(test_prompt)
        
        print("✅ Google AI API is working correctly!")
        print("📋 Sample response:")
        print("-" * 50)
        print(response.content[:200] + "..." if len(response.content) > 200 else response.content)
        print("-" * 50)
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing Google AI API: {str(e)}")
        print("\nTroubleshooting tips:")
        print("1. Verify your API key is correct")
        print("2. Check if you have enabled the Generative AI API in Google Cloud Console")
        print("3. Ensure you have internet connectivity")
        print("4. Try regenerating your API key if the issue persists")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("🌾 AgriAdvisor - Google AI API Test")
    print("=" * 60)
    
    success = test_google_ai()
    
    if success:
        print("\n🎉 All good! You can now run AgriAdvisor with Google AI.")
        print("Run: python src/main.py")
    else:
        print("\n⚠️  Please fix the API key issue before running AgriAdvisor.")
    
    print("=" * 60)