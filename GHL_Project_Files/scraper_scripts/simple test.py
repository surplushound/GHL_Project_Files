print("Python is working!")
print("Testing pandas...")

try:
    import pandas as pd
    print("✅ pandas imported successfully!")
    
    # Create simple test data
    data = {'Test': ['Working'], 'Status': ['Success']}
    df = pd.DataFrame(data)
    df.to_excel('simple_test.xlsx', index=False)
    print("✅ Excel file created: simple_test.xlsx")
    
except ImportError as e:
    print(f"❌ Error: {e}")