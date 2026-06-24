import matplotlib.pyplot as plt
import pandas as pd
from typing import List

class VisualizerConsole:
    @staticmethod
    def render_analysis(dataframe: pd.DataFrame, chunks: List[pd.DataFrame]) -> None:
        chunk_count = len(chunks)
        if chunk_count == 0:
            print("[WARN] Insufficient activity detected for visual rendering.")
            return

        total_panels = chunk_count + 1
        cols = 2
        rows = (total_panels + 1) // cols
        
        fig, axes_array = plt.subplots(rows, cols, figsize=(14, 5 * rows))
        axes = axes_array.flatten()
        
        # Render macro view
        macro_ax = axes[0]
        macro_ax.plot(dataframe['smooth_x'], dataframe['pos_y'], color='#2ca02c', alpha=0.8, linewidth=2.5)
        macro_ax.set_title("Macro Trajectory View", fontsize=14, pad=12)
        macro_ax.set_xlabel("Integrated X", fontsize=11)
        macro_ax.set_ylabel("Constant Y", fontsize=11)
        macro_ax.grid(True, linestyle='--', alpha=0.6)
        
        # Render micro views
        for idx, chunk in enumerate(chunks):
            panel_idx = idx + 1
            if panel_idx < len(axes):
                micro_ax = axes[panel_idx]
                x_series = chunk['smooth_x'].values
                normalized_x = x_series - x_series[0]
                
                micro_ax.plot(normalized_x, marker='x', markersize=5, color='#9467bd', 
                               linewidth=2, label=f'Snippet {idx+1}')
                
                micro_ax.set_title(f"Activity Snippet {idx+1} | {len(chunk)} samples", fontsize=12)
                micro_ax.set_xlabel("Temporal Index", fontsize=10)
                micro_ax.set_ylabel("Delta X", fontsize=10)
                micro_ax.grid(True, linestyle='-.', alpha=0.4)
                micro_ax.legend(loc='upper right', fontsize=9)
                micro_ax.set_ylim(normalized_x.min() - 1, normalized_x.max() + 1)

        # Deactivate empty panels
        for empty_idx in range(total_panels, len(axes)):
            axes[empty_idx].axis('off')

        plt.tight_layout(pad=3.0)
        plt.show()

    @staticmethod
    def display_metrics(total_records: int, segment_summaries: list) -> None:
        print("\n" + "="*60)
        print("                 TRAJECTORY METRICS REPORT")
        print("="*60)
        print(f"Total Datapoints Processed : {total_records}")
        print(f"Isolated Activity Events   : {len(segment_summaries)}\n")
        
        header = f"{'Event':<7} | {'Displacement':<14} | {'Data Points':<13} | {'Signature':<25}"
        print(header)
        print("-" * len(header))
        for i, metrics in enumerate(segment_summaries, start=1):
            print(f"#{i:<6} | {metrics['displacement']:<14} | {metrics['sample_count']:<13} | {metrics['signature']:<25}")
        print("="*60 + "\n")
