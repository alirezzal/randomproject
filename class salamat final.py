import numpy as np
import pandas as pd

class School:
    def __init__(self, age_str, height_str, weight_str):
        # Convert input strings to numpy arrays
        self.age = np.fromstring(age_str, sep=' ', dtype=float)
        self.height = np.fromstring(height_str, sep=' ', dtype=float)
        self.weight = np.fromstring(weight_str, sep=' ', dtype=float)
        
        # Validate input consistency
        self._validate_inputs()
        
        # Calculate means
        self.mean_age = np.mean(self.age)
        self.mean_height = np.mean(self.height)
        self.mean_weight = np.mean(self.weight)
    
    def _validate_inputs(self):
        """Ensure all input arrays have the same length"""
        lengths = {len(self.age), len(self.height), len(self.weight)}
        if len(lengths) != 1:
            raise ValueError("All input lists must have the same number of elements")

def get_school_data(school_name):
    """Get input data for a school from the user"""
    num=input()
    age = input().strip()
    height = input().strip()
    weight = input().strip()
    return School(age, height, weight)

def main():
    # Get input for both schools
    school_a = get_school_data('A')
    school_b = get_school_data('B')

    # Create DataFrame
    df = pd.DataFrame({
        'School': ['A', 'B'],
        'Mean Age': [school_a.mean_age, school_b.mean_age],
        'Mean Height': [school_a.mean_height, school_b.mean_height],
        'Mean Weight': [school_a.mean_weight, school_b.mean_weight]
    })

    # Sort and display results
    sorted_df = df.sort_values(by=['Mean Height', 'Mean Weight'], 
                              ascending=[True, False]).reset_index(drop=True)
    for n in range(2):
        for m in range(1,4):
            print(sorted_df.iloc[n][m])
    
    # Final comparison
    if sorted_df.duplicated(subset=['Mean Height', 'Mean Weight']).any():
        print("Same")
    else:
        print(sorted_df.iloc[0]['School'])

if __name__ == "__main__":
    main()