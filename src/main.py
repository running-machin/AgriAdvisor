#!/usr/bin/env python3
"""
AgriAdvisor: Smart Crop Management and Advisory System
Main entry point for the application
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.crew.agri_crew import AgriAdvisorCrew
from src.utils.file_manager import ensure_output_directory

def get_user_input():
    """Collect user inputs for crop advisory analysis"""
    print("=" * 60)
    print("🌾 Welcome to AgriAdvisor - Smart Crop Management System 🌾")
    print("=" * 60)
    print()
    
    # Get crop name
    crop_name = input("🌱 What crop are you growing or planning to grow? (e.g., wheat, corn, rice): ").strip()
    
    # Get location
    location = input("📍 What's your location? (e.g., Punjab, India): ").strip()
    
    # Get growth stage
    print("\n🌿 Growth Stage Options:")
    print("   1. Planning to grow")
    print("   2. Planting")
    print("   3. Early growth")
    print("   4. Mid growth")
    print("   5. Flowering")
    print("   6. Maturity")
    print("   7. Harvesting")
    
    while True:
        try:
            stage_choice = int(input("Select growth stage (1-7): "))
            stages = {
                1: "planning to grow",
                2: "planting",
                3: "early growth",
                4: "mid growth",
                5: "flowering",
                6: "maturity",
                7: "harvesting"
            }
            if stage_choice in stages:
                growth_stage = stages[stage_choice]
                break
            else:
                print("Please select a number between 1-7")
        except ValueError:
            print("Please enter a valid number")
    
    # Get observed issues
    print("\n🔍 Do you have any observed issues with your crop?")
    print("   Examples: yellowing leaves, pest sightings, stunted growth, brown spots, etc.")
    observed_issues = input("Describe any issues (or press Enter if none): ").strip()
    
    if not observed_issues:
        observed_issues = "No specific issues reported"
    
    return {
        'crop_name': crop_name,
        'location': location,
        'growth_stage': growth_stage,
        'observed_issues': observed_issues
    }

def display_summary(inputs):
    """Display a summary of user inputs"""
    print("\n" + "=" * 60)
    print("📋 INPUT SUMMARY")
    print("=" * 60)
    print(f"🌱 Crop: {inputs['crop_name']}")
    print(f"📍 Location: {inputs['location']}")
    print(f"🌿 Growth Stage: {inputs['growth_stage']}")
    print(f"🔍 Observed Issues: {inputs['observed_issues']}")
    print("=" * 60)
    
    confirm = input("\n✅ Proceed with analysis? (y/n): ").strip().lower()
    return confirm in ['y', 'yes']

def main():
    """Main function to run the AgriAdvisor system"""
    
    # Load environment variables
    load_dotenv()
    
    # Check for required API keys
    required_keys = ['GOOGLE_API_KEY', 'SERPER_API_KEY', 'OPENWEATHER_API_KEY']
    missing_keys = []
    
    for key in required_keys:
        if not os.getenv(key):
            missing_keys.append(key)
    
    if missing_keys:
        print("❌ Error: Missing required API keys:")
        for key in missing_keys:
            print(f"   - {key}")
        print("\nPlease check your .env file and ensure all API keys are set.")
        print("Refer to README.md for setup instructions.")
        sys.exit(1)
    
    try:
        # Ensure output directory exists
        ensure_output_directory()
        
        # Get user inputs
        user_inputs = get_user_input()
        
        # Display summary and confirm
        if not display_summary(user_inputs):
            print("❌ Operation cancelled by user.")
            return
        
        print("\n🚀 Starting AgriAdvisor Analysis...")
        print("This may take a few minutes. Please wait...")
        print("-" * 60)
        
        # Initialize and run the crew
        crew = AgriAdvisorCrew()
        result = crew.run(user_inputs)
        
        print("\n" + "=" * 60)
        print("✅ ANALYSIS COMPLETE!")
        print("=" * 60)
        print("📁 All reports have been saved to the 'outputs' directory:")
        print("   - step1_agronomic_research.md")
        print("   - step2_weather_analysis.md")
        print("   - step3_soil_analysis.md")
        print("   - step4_diagnosis.md")
        print("   - step5_remediation_plan.md")
        print("   - step6_nutrient_plan.md")
        print("   - step7_resource_optimization.md")
        print("   - final_agri_report.md (📌 Main Report)")
        print("\n🌾 Thank you for using AgriAdvisor!")
        
    except KeyboardInterrupt:
        print("\n\n❌ Operation interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An error occurred: {str(e)}")
        print("Please check your API keys and internet connection.")
        sys.exit(1)

if __name__ == "__main__":
    main()