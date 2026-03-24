#!/usr/bin/env python3
"""
Script to manage GB name translations.
Allows you to view, add, and modify French translations for Great Building names.
"""

from translations import get_available_gb_translations, update_gb_translation, add_gb_translation
from gb_data import initialize_gb_data, get_gb_data
import json

def save_translations():
    """Save translations back to the translations.py file."""
    # This would require modifying the translations.py file
    # For now, just print the updated dictionary
    print("Updated translations (copy this to translations.py):")
    print("GB_NAME_TRANSLATIONS = {")
    for gb_name, french_name in get_available_gb_translations().items():
        print(f'    "{gb_name}": "{french_name}",')
    print("}")

def view_all_translations():
    """View all current translations."""
    translations = get_available_gb_translations()
    print("Current GB translations:")
    print("-" * 50)
    for gb_name, french_name in translations.items():
        print(f"{gb_name:<30} -> {french_name}")

def view_missing_translations():
    """View GBs that don't have translations yet."""
    try:
        gb_data = initialize_gb_data()
        all_gbs = gb_data.get_gb_names()
        translations = get_available_gb_translations()
        
        missing = [gb for gb in all_gbs if gb not in translations]
        
        if missing:
            print("GBs without translations:")
            print("-" * 30)
            for gb in missing:
                print(f"  {gb}")
        else:
            print("All GBs have translations!")
            
    except Exception as e:
        print(f"Error: {e}")

def update_translation():
    """Update a specific GB translation."""
    gb_name = input("Enter GB name (English): ").strip()
    if not gb_name:
        print("No GB name provided.")
        return
    
    current_translation = get_available_gb_translations().get(gb_name, "No translation")
    print(f"Current translation: {current_translation}")
    
    new_translation = input("Enter new French translation: ").strip()
    if not new_translation:
        print("No translation provided.")
        return
    
    update_gb_translation(gb_name, new_translation)
    print(f"Updated {gb_name} -> {new_translation}")

def add_new_translation():
    """Add a new GB translation."""
    gb_name = input("Enter GB name (English): ").strip()
    if not gb_name:
        print("No GB name provided.")
        return
    
    french_name = input("Enter French translation: ").strip()
    if not french_name:
        print("No translation provided.")
        return
    
    add_gb_translation(gb_name, french_name)
    print(f"Added {gb_name} -> {french_name}")

def main():
    """Main menu for translation management."""
    while True:
        print("\n" + "="*50)
        print("GB Translation Manager")
        print("="*50)
        print("1. View all translations")
        print("2. View missing translations")
        print("3. Update existing translation")
        print("4. Add new translation")
        print("5. Save translations")
        print("6. Exit")
        
        choice = input("\nChoose an option (1-6): ").strip()
        
        if choice == "1":
            view_all_translations()
        elif choice == "2":
            view_missing_translations()
        elif choice == "3":
            update_translation()
        elif choice == "4":
            add_new_translation()
        elif choice == "5":
            save_translations()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
