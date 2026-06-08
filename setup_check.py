#!/usr/bin/env python3
"""
Setup and validation script for Sinhala Spelling Correction Demo
"""

import sys
import os
from pathlib import Path

def check_files():
    """Check if all required files exist"""
    required_files = [
        'app.py',
        'inference.py',
        'evaluation.py',
        'models.txt',
        'prediction_youtube-sinhala-asr - prediction_youtube-sinhala-asr.csv',
        'requirements.txt',
        'README.md',
        '.gitignore'
    ]
    
    print("📁 Checking required files...")
    all_exist = True
    for file in required_files:
        exists = Path(file).exists()
        status = "✅" if exists else "❌"
        print(f"  {status} {file}")
        if not exists:
            all_exist = False
    
    return all_exist

def check_models_file():
    """Validate models.txt format"""
    print("\n🤖 Checking models.txt...")
    try:
        with open('models.txt', 'r') as f:
            models = [line.strip() for line in f if line.strip()]
        
        print(f"  ✅ Found {len(models)} models")
        if len(models) != 21:
            print(f"  ⚠️  Expected 21 models, found {len(models)}")
        
        # Show first 3 models
        for i, model in enumerate(models[:3], 1):
            print(f"    {i}. {model[:70]}...")
        
        return True
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False

def check_dataset():
    """Validate CSV dataset"""
    print("\n📊 Checking dataset...")
    try:
        import pandas as pd
        df = pd.read_csv('prediction_youtube-sinhala-asr - prediction_youtube-sinhala-asr.csv')
        
        print(f"  ✅ Dataset loaded: {len(df)} rows")
        
        required_cols = ['prediction', 'reference']
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            print(f"  ❌ Missing columns: {missing_cols}")
            return False
        
        print(f"  ✅ Required columns present: {', '.join(required_cols)}")
        print(f"  Sample prediction: {df['prediction'].iloc[0][:70]}...")
        
        return True
    except ImportError:
        print("  ⚠️  pandas not installed (will be installed with pip install -r requirements.txt)")
        return True
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False

def check_dependencies():
    """Check if key dependencies are installed"""
    print("\n📦 Checking dependencies...")
    dependencies = [
        'streamlit',
        'pandas',
        'torch',
        'transformers',
        'plotly',
        'jiwer'
    ]
    
    missing = []
    for dep in dependencies:
        try:
            __import__(dep)
            print(f"  ✅ {dep}")
        except ImportError:
            print(f"  ❌ {dep} (not installed)")
            missing.append(dep)
    
    if missing:
        print(f"\n⚠️  Missing packages. Install with:")
        print(f"  pip install -r requirements.txt")
    
    return len(missing) == 0

def main():
    """Run all checks"""
    print("=" * 60)
    print("🇱🇰 Sinhala Spelling Correction Demo - Setup Check")
    print("=" * 60)
    
    checks = [
        ("Files", check_files),
        ("Models", check_models_file),
        ("Dataset", check_dataset),
        ("Dependencies", check_dependencies),
    ]
    
    results = []
    for name, check_fn in checks:
        try:
            result = check_fn()
            results.append((name, result))
        except Exception as e:
            print(f"\n❌ {name} check failed: {e}")
            results.append((name, False))
    
    print("\n" + "=" * 60)
    print("📋 Summary")
    print("=" * 60)
    
    for name, result in results:
        status = "✅ PASS" if result else "⚠️  NEEDS ATTENTION"
        print(f"  {status}: {name}")
    
    all_pass = all(result for _, result in results)
    
    if all_pass:
        print("\n✅ All checks passed!")
        print("\nTo run the application:")
        print("  streamlit run app.py")
    else:
        print("\n⚠️  Some checks need attention.")
        print("Please fix the issues above before running the app.")
        sys.exit(1)

if __name__ == '__main__':
    main()
