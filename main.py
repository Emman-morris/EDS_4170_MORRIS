import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import os

class GridFrequencyPipeline:
    def __init__(self, filename):
        self.raw_path = f"data/{filename}"
        self.cleaned_path = "data/dataset_cleaned.csv"
        self.df = None
        self.extreme_df = None
        
        # Ensure output directories exist for GitHub structure [cite: 84-88]
        os.makedirs("data", exist_ok=True)
        os.makedirs("outputs", exist_ok=True)

    def ingest_data(self):
        """Module 1: Data Ingestion with Robust Error Handling [cite: 49]"""
        try:
            if not os.path.exists(self.raw_path):
                raise FileNotFoundError(f"Missing source file at {self.raw_path}")
            self.df = pd.read_csv(self.raw_path)
            print(f"Ingestion Successful: {len(self.df)} records loaded.")
        except Exception as e:
            print(f"Ingestion Error: {e}")

    def clean_data(self):
        """Module 2: Automated Data Cleaning & Type Correction [cite: 52-55]"""
        try:
            if self.df is not None:
                # Remove nulls and duplicates [cite: 53-54]
                self.df = self.df.dropna().drop_duplicates()
                
                # Correct Data Types for the assigned column
                self.df['Frequency (Hz)'] = pd.to_numeric(self.df['Frequency (Hz)'], errors='coerce')
                self.df = self.df.dropna(subset=['Frequency (Hz)'])
                
                self.df.to_csv(self.cleaned_path, index=False)
                print(f"Cleaning Complete. Processed data saved to {self.cleaned_path}")
        except Exception as e:
            print(f"Cleaning Error: {e}")

    def apply_extreme_filter(self):
        """Module 3: Extreme Event Extraction (Unique Filter Logic) [cite: 43]"""
        try:
            # Isolating grid instability events outside 60 +/- 0.05 Hz
            self.extreme_df = self.df[
                (self.df['Frequency (Hz)'] > 60.05) | (self.df['Frequency (Hz)'] < 59.95)
            ].copy()
            
            print(f"Filter Applied: {len(self.extreme_df)} extreme volatility events isolated.")
        except KeyError:
            print("Column Error: 'Frequency (Hz)' column not found. Check CSV headers.")

    def run_engineering_analytics(self):
        """Module 4: Engineering Analytics using NumPy [cite: 50, 58]"""
        try:
            # Convert to NumPy array for mandatory statistical computing
            freq_data = self.extreme_df['Frequency (Hz)'].to_numpy()
            
            stats = {
                "Mean": np.mean(freq_data),
                "Median": np.median(freq_data),
                "Std Dev": np.std(freq_data),
                "Variance": np.var(freq_data)
            }
            
            # Numerical Transformation: Absolute Deviation from Nominal (60Hz)
            self.extreme_df['deviation'] = np.abs(freq_data - 60.0)
            
            print("\n--- GRD-03 Numerical Results ---")
            for key, val in stats.items():
                print(f"{key}: {val:.6f}")
                
            return stats
        except Exception as e:
            print(f"Analytics Error: {e}")

    def generate_visualizations(self):
        """Module 5: Static and Animated Visualizations [cite: 63-64]"""
        try:
            # --- STATIC GRAPHS (Minimum of 3) ---
            # 1. Histogram
            plt.figure(figsize=(10,6))
            plt.hist(self.extreme_df['Frequency (Hz)'], bins=30, color='skyblue', edgecolor='black')
            plt.title("Distribution of Extreme Frequency Excursions")
            plt.xlabel("Frequency (Hz)")
            plt.ylabel("Count")
            plt.savefig("outputs/static_histogram.png")
            
            # 2. Boxplot
            plt.figure(figsize=(10,6))
            plt.boxplot(self.extreme_df['Frequency (Hz)'])
            plt.title("Grid Frequency Volatility Spread")
            plt.ylabel("Hz")
            plt.savefig("outputs/static_boxplot.png")

            # 3. Scatter Plot (Chronological)
            plt.figure(figsize=(10,6))
            plt.scatter(self.extreme_df.index, self.extreme_df['Frequency (Hz)'], alpha=0.5)
            plt.title("Frequency Excursions Over Observation Index")
            plt.xlabel("Index")
            plt.ylabel("Frequency (Hz)")
            plt.savefig("outputs/static_scatter.png")

            # --- ANIMATED GRAPHS (Minimum of 2) ---
            # 1. Animated Volatility
            fig1 = px.scatter(self.extreme_df, x=self.extreme_df.index, y="Frequency (Hz)", 
                             animation_frame=self.extreme_df.index, 
                             title="Animated Frequency Instability Timeline")
            fig1.write_html("outputs/animation_volatility.html")
            
            # 2. Animated Distribution
            # Assumes a 'node_id' or 'region' column exists
            anim_col = 'node_id' if 'node_id' in self.extreme_df.columns else 'Frequency (Hz)'
            fig2 = px.histogram(self.extreme_df, x="Frequency (Hz)", 
                               animation_frame=anim_col, title=f"Animation 2: Shift by {anim_col}")
            fig2.write_html("outputs/animation_distribution.html")
            
            print("Visualizations generated and saved to /outputs")
        except Exception as e:
            print(f"Visualization Error: {e}")

# --- EXECUTION BLOCK ---
if __name__ == "__main__":
    pipeline = GridFrequencyPipeline("smart_grid_monitoring.csv")
    pipeline.ingest_data()
    
    if pipeline.df is not None:
        pipeline.clean_data()
        pipeline.apply_extreme_filter()
        
        if not pipeline.extreme_df.empty:
            pipeline.run_engineering_analytics()
            pipeline.generate_visualizations()
        else:
            print("No extreme events found. Check filtering thresholds.")